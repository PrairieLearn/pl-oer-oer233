module encoder(O1, O0, valid, I3, I2, I1, I0);
    output      O1, O0, valid;
    input       I3, I2, I1, I0;

    wire  wA, wB, wC, wD;

    assign wA = ~I3 & ~I2 & ~I1 & I0;
    assign wB = ~I3 & ~I2 & I1 & ~I0;
    assign wC = ~I3 & I2 & ~I1 & ~I0;
    assign wD = I3 & ~I2 & ~I1 & ~I0;

    assign O1 = wC | wD;
    assign O0 = wB | wD;
    assign valid = wA | wB | wC | wD;

endmodule // encoder
