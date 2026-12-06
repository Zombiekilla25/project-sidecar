`timescale 1ns/1ps
module BSCANE2 #(parameter integer JTAG_CHAIN=1)(
    output wire CAPTURE, DRCK, RESET, RUNTEST, SEL, SHIFT, TCK, TDI, TMS, UPDATE,
    input wire TDO
);
    assign {RESET, RUNTEST, TMS, UPDATE} = 0;
    assign TCK = tb_native.tck;
    assign CAPTURE = tb_native.capture;
    assign SHIFT = tb_native.shift;
    assign SEL = tb_native.chain == JTAG_CHAIN;
    assign DRCK = TCK && SEL;
    assign TDI = tb_native.tdi;
    assign tb_native.tdo[JTAG_CHAIN] = TDO;
endmodule

module tb_native;
    reg core_clk = 0;
    always #3 core_clk = !core_clk;
    reg tck = 0, capture = 0, shift = 0, tdi = 0;
    wire [3:1] tdo;
    integer chain = 0;
    phk2_fk33_v3_top dut (.clk_p(core_clk), .clk_n(!core_clk));
    reg [1263:0] tx, rx;
    integer commands, count, parsed, i;
    reg [8191:0] line;
    task automatic tick;
        begin
            #4 tck = 1;
            #4 tck = 0;
        end
    endtask
    initial begin
        repeat (20) tick();
        commands = 0;
        while ($fgets(line, 32'h80000000) != 0) begin
            parsed = $sscanf(line, "%d %d %h", chain, count, tx);
            if (parsed == 1 && chain == 0) begin
                $display("SCAN_TERMINAL commands=%0d", commands);
                $finish;
            end
            if (parsed != 3 || chain < 1 || chain > 3 || count < 1 || count > 158)
                $fatal(1, "invalid simulation scan command");
            rx = 0;
            capture = 1;
            tick();
            capture = 0;
            shift = 1;
            for (i = 0; i < 8*count; i = i + 1) begin
                tdi = tx[i];
                #1;
                rx[i] = tdo[chain];
                tick();
            end
            shift = 0;
            chain = 0;
            repeat (4) tick();
            commands = commands + 1;
            $display("SCAN_REPLY %h", rx);
            $fflush();
        end
        $fatal(1, "missing terminal command");
    end
endmodule
