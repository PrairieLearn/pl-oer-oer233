// lru_shifter circuit
module lru_shifter(lru, num_access, clk, reset);
	output[1:0] lru;
	input [1:0] num_access;
	input clk, reset;

	wire [1:0] d3, q3, q2, q1, q0;

	dffe #1 reg3_1(q3[1], num_access[1], clk, 1'b1, reset);
	dffe #1 reg3_0(q3[0], num_access[0], clk, 1'b1, reset);
	dffe #1 reg2_1(q2[1], q3[1], clk, pos_eq[2] | pos_eq[1] | pos_eq[0], reset);
	dffe #0 reg2_0(q2[0], q3[0], clk, pos_eq[2] | pos_eq[1] | pos_eq[0], reset);
	dffe #0 reg1_1(q1[1], q2[1], clk, pos_eq[1] | pos_eq[0], reset);
	dffe #1 reg1_0(q1[0], q2[0], clk, pos_eq[1] | pos_eq[0], reset);
	dffe #0 reg0_1(q0[1], q1[1], clk, pos_eq[0], reset);
	dffe #0 reg0_0(q0[0], q1[0], clk, pos_eq[0], reset);

	wire [2:0] pos_eq;

	comparator compareNumber0(pos_eq[0], num_access, q0);
	comparator compareNumber1(pos_eq[1], num_access, q1);
	comparator compareNumber2(pos_eq[2], num_access, q2);

	assign lru = q0;

endmodule

