## How it works

Simple 4-bit combinational ALU calculator. Inputs `a` (`ui_in[3:0]`) and `b` (`ui_in[7:4]`) are processed based on the 2-bit opcode `op` (`uio_in[1:0]`):
- `00`: addition (`a + b`)
- `01`: subtraction (`a - b`)
- `10`: multiplication (`a * b`)
- `11`: left shift (`a << 1`)

The 8-bit result is driven onto `uo_out[7:0]`.

## How to test

Set `ui_in[3:0]` to operand A, `ui_in[7:4]` to operand B, and `uio_in[1:0]` to the desired operation code. Read the result from `uo_out[7:0]`.

## External hardware

Switches or logic analyzer on inputs, LEDs on outputs.
