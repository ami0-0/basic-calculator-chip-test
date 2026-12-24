`default_nettype none

module tt_um_my_calculator (
    input  wire [7:0] ui_in,    // dedicated inputs
    output wire [7:0] uo_out,   // dedicated outputs
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (0=input, 1=output)
    input  wire       ena,
    input  wire       clk,
    input  wire       rst_n
);
    // Разбиваем 8 входных ножек ui_in: 4 бита на число A, 4 бита на число B
    wire [3:0] a = ui_in[3:0];
    wire [3:0] b = ui_in[7:4];
    // Код операции берем с первых двух ножек uio_in
    wire [1:0] op = uio_in[1:0];

    reg [7:0] result;
    always @(*) begin
        case (op)
            2'b00: result = a + b;
            2'b01: result = a - b;
            2'b10: result = a * b;
            2'b11: result = a << 1;
            default: result = 8'd0;
        endcase
    end

    assign uo_out  = result;
    assign uio_out = 8'b0;
    assign uio_oe  = 8'b0; // настраиваем uio как входы

    // Глушим предупреждения о неиспользуемых сигналах
    wire _unused = &{ena, clk, rst_n, uio_in[7:2], 1'b0};
endmodule
