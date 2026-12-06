`timescale 1ns/1ps
module phk2_v3_scan_bridge #(
    parameter integer FIFO_BITS = 9
) (
    input wire core_clk, core_rst, tck,
    input wire cap1, sh1, cap2, sh2, cap3, sh3, tdi2,
    output wire tdo1, tdo3
);
    // USER2 sends one complete PHK frame LSB first. USER1 always shifts 70 bytes:
    // a PHK response followed by zeros. USER3 bit 1 exposes a complete slot.
    localparam [6:0] SLOT_BYTES = 70;
    (* ASYNC_REG="TRUE", SHREG_EXTRACT="NO" *) reg [1:0] scan_rst = 2'b11;
    always @(posedge tck or posedge core_rst)
        if (core_rst) scan_rst <= 2'b11;
        else scan_rst <= {scan_rst[0], 1'b0};

    reg [6:0] rx_shift = 0;
    reg [2:0] rx_bits = 0, tx_bits = 0;
    reg overrun = 0;
    wire rx_full, rx_empty, tx_full, tx_empty;
    wire [7:0] rx_data, tx_data;
    wire [FIFO_BITS:0] tx_read_count, tx_write_count;
    wire rx_byte = sh2 && !cap2 && rx_bits == 7;
    wire tx_byte = sh1 && !cap1 && tx_bits == 7 && !tx_empty;

    always @(posedge tck) begin
        if (scan_rst[1]) begin
            rx_bits <= 0;
            rx_shift <= 0;
            tx_bits <= 0;
            overrun <= 0;
        end else begin
            if (cap2) rx_bits <= 0;
            else if (sh2) begin
                rx_bits <= rx_bits + 1'b1;
                rx_shift <= {tdi2, rx_shift[6:1]};
                if (rx_byte && rx_full) overrun <= 1;
            end
            if (cap1) tx_bits <= 0;
            else if (sh1) tx_bits <= tx_bits + 1'b1;
        end
    end
    // FWFT stays on the current byte until bit 7 is shifted. Capture never
    // pops a byte. In particular there is no speculative next-byte consumption.
    assign tdo1 = !tx_empty && !scan_rst[1] ? tx_data[tx_bits] : 1'b0;

    wire decoder_ready, decoder_fault;
    wire cmd_valid, cmd_ready, endpoint_ready;
    wire [7:0] opcode;
    wire [15:0] sequence_id, length;
    wire [1151:0] payload;
    phk2_async_fifo #(.WIDTH(8), .ADDR_BITS(FIFO_BITS), .GUARD_XPM_RESET(1)) input_fifo (
        .wr_clk(tck), .wr_arst(scan_rst[1]), .wr_en(rx_byte && !scan_rst[1] && !rx_full),
        .wr_data({tdi2, rx_shift}), .wr_full(rx_full), .wr_count(),
        .rd_clk(core_clk), .rd_arst(core_rst), .rd_en(!rx_empty && decoder_ready),
        .rd_data(rx_data), .rd_empty(rx_empty), .rd_count()
    );
    phk2_protocol_decoder #(.MAX_PAYLOAD(144)) decoder (
        .clk(core_clk), .rst(core_rst), .byte_valid(!rx_empty), .byte_ready(decoder_ready), .byte_data(rx_data),
        .cmd_valid(cmd_valid), .cmd_ready(cmd_ready), .cmd_opcode(opcode), .cmd_sequence(sequence_id),
        .cmd_length(length), .cmd_payload(payload), .sticky_error(decoder_fault), .error_code()
    );

    wire frame_done, digest_pending, wire_valid;
    wire [7:0] wire_data;
    reg [6:0] stored_bytes;
    reg padding;
    wire write_byte = !tx_full && (padding || wire_valid);

    (* ASYNC_REG="TRUE", SHREG_EXTRACT="NO" *) reg [1:0] overrun_core = 0;
    always @(posedge core_clk)
        if (core_rst) overrun_core <= 0;
        else overrun_core <= {overrun_core[0], overrun};

    wire link_ready = tx_write_count == 0 && !padding && !decoder_fault && !overrun_core[1];
    assign cmd_ready = endpoint_ready && link_ready;
    phk2_v3_mailbox endpoint (
        .clk(core_clk), .rst(core_rst), .cmd_valid(cmd_valid && link_ready),
        .cmd_ready(endpoint_ready), .cmd_opcode(opcode), .cmd_sequence(sequence_id),
        .cmd_length(length), .cmd_payload(payload), .tx_valid(wire_valid),
        .tx_ready(!tx_full && !padding), .tx_data(wire_data),
        .frame_done(frame_done), .digest_pending(digest_pending)
    );
    always @(posedge core_clk) begin
        if (core_rst) begin
            stored_bytes <= 0;
            padding <= 0;
        end else if (frame_done) begin
            padding <= stored_bytes < SLOT_BYTES;
            if (stored_bytes == SLOT_BYTES) stored_bytes <= 0;
        end else if (write_byte) begin
            if (padding && stored_bytes == SLOT_BYTES - 1'b1) begin
                stored_bytes <= 0;
                padding <= 0;
            end else stored_bytes <= stored_bytes + 1'b1;
        end
    end

    phk2_async_fifo #(.WIDTH(8), .ADDR_BITS(FIFO_BITS), .GUARD_XPM_RESET(1)) output_fifo (
        .wr_clk(core_clk), .wr_arst(core_rst), .wr_en(write_byte), .wr_data(padding ? 8'b0 : wire_data),
        .wr_full(tx_full), .wr_count(tx_write_count),
        .rd_clk(tck), .rd_arst(scan_rst[1]), .rd_en(tx_byte && !scan_rst[1]),
        .rd_data(tx_data), .rd_empty(tx_empty), .rd_count(tx_read_count)
    );
    // Async levels only. The complete-slot check uses the local read count.
    (* ASYNC_REG="TRUE", SHREG_EXTRACT="NO" *) reg [1:0] status_meta = 0, status_sync = 0;
    reg [31:0] status_shift = 0;
    always @(posedge tck) begin
        if (scan_rst[1]) begin
            status_meta <= 0;
            status_sync <= 0;
            status_shift <= 0;
        end else begin
            status_meta <= {decoder_fault, digest_pending};
            status_sync <= status_meta;
            if (cap3) status_shift <= {27'b0, overrun, 1'b0, status_sync[1],
                                        (!tx_empty && tx_read_count == SLOT_BYTES), status_sync[0]};
            else if (sh3) status_shift <= {1'b0, status_shift[31:1]};
        end
    end
    assign tdo3 = status_shift[0];
endmodule
