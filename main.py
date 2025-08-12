def on_button_pressed_a():
    global amazonas
    amazonas += 1
    basic.show_string("A")
    basic.show_number(amazonas)
    basic.pause(1000)
    basic.clear_screen()
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_ab():
    global mata_atlanteca
    mata_atlanteca += 1
    basic.show_string("m")
    basic.show_number(mata_atlanteca)
    basic.pause(1000)
    basic.clear_screen()
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_button_pressed_b():
    global cerrado
    cerrado += 1
    basic.show_string("c")
    basic.show_number(cerrado)
    basic.pause(1000)
    basic.clear_screen()
input.on_button_pressed(Button.B, on_button_pressed_b)

mata_atlanteca = 0
cerrado = 0
amazonas = 0
amazonas = 0
cerrado = 0
mata_atlanteca = 0