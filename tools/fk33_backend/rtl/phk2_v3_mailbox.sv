`timescale 1ns/1ps
// Dedicated PHK profile. A command always replies before the host sends the next.
module phk2_v3_mailbox (
    input wire clk, rst,
    input wire cmd_valid, output wire cmd_ready,
    input wire [7:0] cmd_opcode,
    input wire [15:0] cmd_sequence, cmd_length,
    input wire [1151:0] cmd_payload,
    output wire tx_valid, input wire tx_ready, output wire [7:0] tx_data,
    output wire frame_done, output wire digest_pending
);
    localparam [7:0] HELLO=8'h01, OPEN=8'h30, PUT=8'h31, TAKE=8'h32, CANCEL=8'h33;
    localparam [15:0] BAD_OP=1, BAD_LEN=2, STALE=4, BUSY=5, DUPLICATE=8, NOT_READY=9;
    localparam [1:0] COMMAND=0, START_FRAME=1, SEND_FRAME=2;
    reg [1:0] state;
    reg [7:0] reply_opcode;
    reg [15:0] reply_sequence, reply_length;
    reg [447:0] reply;
    reg reply_error;
    reg [63:0] generation, last_sequence;
    reg pending, armed;

    wire [63:0] requested_gen = cmd_payload[0+:64];
    wire [63:0] requested_seq = cmd_payload[64+:64];
    wire accept = cmd_valid && cmd_ready;
    wire generation_matches = armed && requested_gen == generation;
    wire same_slot = generation_matches && requested_seq != 0 && requested_seq == last_sequence;
    wire open_generation = accept && cmd_opcode == OPEN && cmd_length == 40 &&
                           requested_gen > generation && cmd_payload[64+:256] != 0;
    wire cancel_slot = accept && cmd_opcode == CANCEL && cmd_length == 16 && same_slot && pending;
    wire put_valid = accept && cmd_opcode == PUT && cmd_length == 144 &&
                     generation_matches && !pending && requested_seq > last_sequence;
    wire req_ready, rsp_valid;
    wire [447:0] rsp;
    wire take_slot = accept && cmd_opcode == TAKE && cmd_length == 16 && same_slot && pending && rsp_valid;

    assign cmd_ready = state == COMMAND && !rst;
    assign digest_pending = pending;
    fk33_v3_digest_canary digest (
        .clk(clk), .rst(rst), .cancel(open_generation || cancel_slot),
        .active_generation(generation), .req_valid(put_valid), .req_ready(req_ready), .req(cmd_payload),
        .rsp_valid(rsp_valid), .rsp_ready(take_slot), .rsp(rsp)
    );

    wire enc_ready;
    phk2_protocol_response_encoder #(.MAX_PAYLOAD(56)) frame (
        .clk(clk), .rst(rst), .start(state == START_FRAME), .ready(enc_ready),
        .request_opcode(reply_opcode), .error_response(reply_error),
        .sequence_id(reply_sequence), .payload_length(reply_length), .payload(reply),
        .tx_valid(tx_valid), .tx_ready(tx_ready), .tx_data(tx_data),
        .busy(), .done(frame_done), .length_error()
    );

    task automatic refuse(input [15:0] reason);
        begin
            reply_error <= 1;
            reply_length <= 2;
            reply <= {432'b0, reason};
        end
    endtask

    always @(posedge clk) begin
        if (rst) begin
            generation <= 0;
            last_sequence <= 0;
            pending <= 0;
            armed <= 0;
            state <= COMMAND;
            reply_opcode <= 0;
            reply_sequence <= 0;
            reply_length <= 0;
            reply <= 0;
            reply_error <= 0;
        end else begin
            if (state == START_FRAME && enc_ready) state <= SEND_FRAME;
            if (state == SEND_FRAME && frame_done) state <= COMMAND;
            if (accept) begin
                state <= START_FRAME;
                reply_opcode <= cmd_opcode;
                reply_sequence <= cmd_sequence;
                reply_length <= 0;
                reply <= 0;
                reply_error <= 0;
                case (cmd_opcode)
                    HELLO: if (cmd_length != 0) refuse(BAD_LEN);
                        else begin
                            reply_length <= 14;
                            reply[111:0] <= {32'h00000100, 16'd56, 16'd1, 16'd144, 16'h0301, 8'd0, 8'd1};
                        end
                    OPEN: if (cmd_length != 40) refuse(BAD_LEN);
                        else if (!open_generation) refuse(STALE);
                        else begin
                            generation <= requested_gen;
                            armed <= 1;
                            last_sequence <= 0;
                            pending <= 0;
                            reply_length <= 40;
                            reply[319:0] <= cmd_payload[319:0];
                        end
                    PUT: if (cmd_length != 144) refuse(BAD_LEN);
                        else if (!generation_matches) refuse(STALE);
                        else if (requested_seq <= last_sequence) refuse(DUPLICATE);
                        else if (pending || !req_ready) refuse(BUSY);
                        else begin
                            last_sequence <= requested_seq;
                            pending <= 1;
                            reply_length <= 16;
                            reply[127:0] <= cmd_payload[127:0];
                        end
                    TAKE: if (cmd_length != 16) refuse(BAD_LEN);
                        else if (!same_slot) refuse(STALE);
                        else if (!pending || !rsp_valid) refuse(NOT_READY);
                        else begin
                            pending <= 0;
                            reply_length <= 56;
                            reply <= rsp;
                        end
                    CANCEL: if (cmd_length != 16) refuse(BAD_LEN);
                        else if (!same_slot || !pending) refuse(STALE);
                        else begin
                            pending <= 0;
                            armed <= 0;
                            reply_length <= 16;
                            reply[127:0] <= cmd_payload[127:0];
                        end
                    default: refuse(BAD_OP);
                endcase
            end
        end
    end
endmodule
