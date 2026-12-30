DIGITAL CONTROLLER - TASK 1

1. OVERVIEW
A combinational controller written in Verilog. The practice data is synthetic (a fictional case).

2. INPUTS AND OUTPUT
Inputs: reset, enable, input_a, input_b (unitless, 0 or 1). Output: output_y.

3. LOGIC
output_y = (~reset) & enable & input_a & input_b

4. CLOCK AND RESET ASSUMPTIONS
No clock was provided, so the design is combinational and stores no state.
Reset is active high, takes effect immediately and overrides all other inputs.

5. TOOLS
Python 3 (data checks). Verilog testbench for EDA Playground with Icarus Verilog.

6. STEPS
a) Input files are kept unchanged in 01_Input_Files.
b) Run: python 03_Output_Files/run.py > 05_Evidence/validation-log.txt
c) On EDA Playground, paste digital_controller.v into the design pane and
   tb_digital_controller.v into the testbench pane, select Icarus Verilog and run.

7. VALIDATION
Python: 16 of 16 data rows and 4 of 4 validation cases passed (validation-log.txt).
Verilog simulation (EDA Playground, Icarus Verilog 12.0): 16 of 16 cases passed
(digital_controller_simulation.png). The log shows a time-unit warning because
digital_controller.v has no timescale line; it has no delays, so results are unaffected.

8. LIMITATIONS
Missing and invalid inputs are rejected by the Python check only, not by the RTL.
No timing analysis or synthesis was done.
