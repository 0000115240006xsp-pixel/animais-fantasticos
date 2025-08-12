input.onButtonPressed(Button.A, function () {
    amazonas += 1
    basic.showString("A")
    basic.showNumber(amazonas)
    basic.pause(1000)
    basic.clearScreen()
})
input.onButtonPressed(Button.AB, function () {
    mata_atlanteca += 1
    basic.showString("m")
    basic.showNumber(mata_atlanteca)
    basic.pause(1000)
    basic.clearScreen()
})
input.onButtonPressed(Button.B, function () {
    cerrado += 1
    basic.showString("c")
    basic.showNumber(cerrado)
    basic.pause(1000)
    basic.clearScreen()
})
let mata_atlanteca = 0
let cerrado = 0
let amazonas = 0
amazonas = 0
cerrado = 0
mata_atlanteca = 0
