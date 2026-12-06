set_property PACKAGE_PIN BC26 [get_ports clk_p]
set_property PACKAGE_PIN BC27 [get_ports clk_n]
set_property IOSTANDARD LVDS [get_ports {clk_p clk_n}]
create_clock -name fk33_ref_200 -period 5.000 [get_ports clk_p]
# Review bound for the trial's supported TCK ceiling; no clock-group/false-path waiver.
create_clock -name phk_tck_5 -period 200.000 [get_pins user1/TCK]
