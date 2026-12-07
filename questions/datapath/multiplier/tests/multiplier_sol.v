// multiplier circuit
module multiplier(product, done, X, Y, start, clk, reset);
	output [7:0] product;
	output done;
	input [3:0] X, Y;
	input start, clk, reset;

	wire [7:0] A_d, A_q, A_shifted, X_extended;
	wire [3:0] B_d, B_q, B_shifted;
	wire [7:0] P_d, P_q;
	wire LAB, LP, SAB, OP, B_zero;

	assign X_extended = {4'b0, X};

	left_shifter #(8) shiftA(A_shifted, A_q);
	right_shifter shiftB(B_shifted, B_q);
	mux2 #(8) selectA(A_d, X_extended, A_shifted, SAB);
	mux2 selectB(B_d, Y, B_shifted, SAB);
	alu #(8) updateP(P_d, P_q, A_q, OP);

	register #(8) regA(A_q, A_d, clk, LAB, reset);
	register regB(B_q, B_d, clk, LAB, reset);
	register #(8) regP(P_q, P_d, clk, LP, reset);

	isZero checkB(B_zero, B_q);
	multiplier_control control(LAB, LP, SAB, OP, done, start, B_zero, B_q[0], clk, reset);

	assign product = P_q;

endmodule
