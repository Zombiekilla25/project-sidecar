`timescale 1ns/1ps
// Dedicated native canary image. The legacy PHK board top is unchanged.
module phk2_fk33_v3_top(input wire clk_p, clk_n);
    wire core_clk, core_rst;
`ifdef PHK2_SIM
    reg [3:0] release_pipe = 0;
    always @(posedge clk_p) release_pipe <= {release_pipe[2:0], 1'b1};
    assign core_clk = clk_p;
    assign core_rst = !release_pipe[3];
`else
    phk2_fk33_clockgen clockgen(.clk_p(clk_p), .clk_n(clk_n), .core_clk(core_clk), .core_rst(core_rst));
`endif
    wire tck, tdi2, tdo1, tdo3;
    wire cap_raw1, sh_raw1, sel1;
    wire cap_raw2, sh_raw2, sel2;
    wire cap_raw3, sh_raw3, sel3;
    BSCANE2 #(.JTAG_CHAIN(1)) user1 (
        .CAPTURE(cap_raw1), .DRCK(), .RESET(), .RUNTEST(), .SEL(sel1), .SHIFT(sh_raw1),
        .TCK(tck), .TDI(), .TMS(), .UPDATE(), .TDO(tdo1)
    );
    BSCANE2 #(.JTAG_CHAIN(2)) user2 (
        .CAPTURE(cap_raw2), .DRCK(), .RESET(), .RUNTEST(), .SEL(sel2), .SHIFT(sh_raw2),
        .TCK(), .TDI(tdi2), .TMS(), .UPDATE(), .TDO(1'b0)
    );
    BSCANE2 #(.JTAG_CHAIN(3)) user3 (
        .CAPTURE(cap_raw3), .DRCK(), .RESET(), .RUNTEST(), .SEL(sel3), .SHIFT(sh_raw3),
        .TCK(), .TDI(), .TMS(), .UPDATE(), .TDO(tdo3)
    );
    wire cap1 = sel1 && cap_raw1;
    wire sh1 = sel1 && sh_raw1;
    wire cap2 = sel2 && cap_raw2;
    wire sh2 = sel2 && sh_raw2;
    wire cap3 = sel3 && cap_raw3;
    wire sh3 = sel3 && sh_raw3;
    phk2_v3_scan_bridge bridge (.*);
endmodule
