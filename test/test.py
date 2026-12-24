import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")

    # Запускаем тактовый генератор (нужен для шаблона)
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Сброс
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)
    dut.rst_n.value = 1

    dut._log.info("Testing 4-bit calculator")

    # Подаем a = 3 (нижние 4 бита), b = 5 (верхние 4 бита): (5 << 4) | 3 = 0x53
    dut.ui_in.value = (5 << 4) | 3

    # 00: сложение (3 + 5 = 8)
    dut.uio_in.value = 0b00
    await ClockCycles(dut.clk, 1)
    assert dut.uo_out.value == 8

    # 01: вычитание (5 - 3 = 2) -> или для 3 - 5 в 8-битах будет 254 (0xFE)
    dut.ui_in.value = (3 << 4) | 5  # a = 5, b = 3
    dut.uio_in.value = 0b01
    await ClockCycles(dut.clk, 1)
    assert dut.uo_out.value == 2

    # 10: умножение (5 * 3 = 15)
    dut.uio_in.value = 0b10
    await ClockCycles(dut.clk, 1)
    assert dut.uo_out.value == 15

    # 11: сдвиг влево (5 << 1 = 10)
    dut.uio_in.value = 0b11
    await ClockCycles(dut.clk, 1)
    assert dut.uo_out.value == 10
