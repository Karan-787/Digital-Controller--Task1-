`timescale 1ns/1ns
module tb_digital_controller;
    reg reset, enable, input_a, input_b;
    wire output_y;
    reg expected;
    integer i, passed;

    digital_controller dut (
        .reset(reset), .enable(enable),
        .input_a(input_a), .input_b(input_b),
        .output_y(output_y)
    );

    initial begin
        passed = 0;
        $display("case reset enable a b | expected observed result");
        for (i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b} = i[3:0];
            expected = (i == 7);  // practice data: only case T08 expects 1
            #10;
            if (output_y === expected) passed = passed + 1;
            $display("T%02d    %b     %b    %b %b |    %b        %b      %s",
                     i + 1, reset, enable, input_a, input_b, expected, output_y,
                     (output_y === expected) ? "PASS" : "FAIL");
        end
        $display("%0d of 16 cases passed", passed);
        $finish;
    end
endmodule
