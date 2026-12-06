`timescale 1ns/1ps
// Fixed little-endian payloads at a same-clock ready/valid boundary.
// Low byte is first on the host wire. One digest slot per card endpoint.
module fk33_v3_digest_canary (
    input wire clk, input wire rst, input wire cancel,
    input wire [63:0] active_generation,
    input wire req_valid, output wire req_ready,
    input wire [1151:0] req,
    output wire rsp_valid, input wire rsp_ready,
    output wire [447:0] rsp
);
    localparam IDLE = 2'd0, HASH = 2'd1, CHECK = 2'd2, REPLY = 2'd3;
    reg [1:0] state;
    reg [63:0] generation, seq_id;
    reg [255:0] target, digest;
    reg hit;

    wire hash_ready, hash_done;
    wire [255:0] hash_digest;
    wire live = !rst && !cancel;
    wire current = live && (generation == active_generation);
    wire start = req_valid && req_ready &&
                 (req[63:0] == active_generation) &&
                 (req[63:0] != 0) && (req[127:64] != 0);

    assign req_ready = live && (state == IDLE) && hash_ready;
    assign rsp_valid = current && (state == REPLY);
    assign rsp = {56'b0, 7'b0, hit, digest, seq_id, generation};

    phk2_blake3_keyed_block_seq hash_engine (
        .clk(clk), .rst(rst), .start(start), .ready(hash_ready),
        .key(req[383:128]), .message(req[895:384]), .busy(),
        .done(hash_done), .round_count(), .digest(hash_digest)
    );

    always @(posedge clk) begin
        if (rst) begin
            state <= IDLE;
            generation <= 0;
            seq_id <= 0;
            target <= 0;
            digest <= 0;
            hit <= 0;
        end else if (cancel || ((state != IDLE) && !current)) begin
            // A canceled hash may drain internally. req_ready waits for it.
            state <= IDLE;
        end else begin
            case (state)
                IDLE: if (start) begin
                    generation <= req[63:0];
                    seq_id <= req[127:64];
                    target <= req[1151:896];
                    state <= HASH;
                end
                HASH: if (hash_done) begin
                    digest <= hash_digest;
                    state <= CHECK;
                end
                CHECK: begin
                    hit <= digest <= target;
                    state <= REPLY;
                end
                REPLY: if (rsp_ready) state <= IDLE;
                default: state <= IDLE;
            endcase
        end
    end
endmodule
