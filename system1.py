import tkinter as tk
import turtle

# Create main window
root = tk.Tk()
root.title("L-System Fractal Architect")
root.geometry("900x600")
#create canvas

# Create canvas (drawing area)
canvas = tk.Canvas(
    root,
    width=600,
    height=600,
    bg="white"
)

# Place canvas on the left
canvas.pack(side=tk.LEFT)

#create turtle screen on canvas
screen=turtle.TurtleScreen(canvas)
screen.bgcolor("white")

#create turtle
t=turtle.RawTurtle(screen)
t.speed(0)
def expand_lsystem(axiom, rules, iterations):
    current = axiom
    for _ in range(iterations):
        new_string = ""
        for char in current:
            if char in rules:
                new_string += rules[char]
            else:
                new_string += char
        current = new_string
    return current

def draw_lsystem(instructions, angle, step=14):
    t.clear()
    t.penup()
    t.goto(0, -220)
    t.setheading(90)
    t.pendown()
    
    stack=[]

    for char in instructions:
        if char == "F":
            t.forward(step)
        elif char == "+":
            t.right(angle)
        elif char == "-":
            t.left(angle)
        elif char == "[":
            # Save state
            position = t.position()
            heading = t.heading()
            stack.append((position, heading))

        elif char == "]":
            # Restore state
            position, heading = stack.pop()
            t.penup()
            t.goto(position)
            t.setheading(heading)
            t.pendown()

# ===== BUTTON ACTION =====
def generate():
    axiom = axiom_entry.get()
    rule_text = rule_entry.get()
    angle = float(angle_entry.get())
    iterations = int(iter_entry.get())

    # Parse rule (example: F:F+F-F+F)
    symbol, replacement = rule_text.split(":")
    rules = {symbol: replacement}

    instructions = expand_lsystem(axiom, rules, iterations)
    draw_lsystem(instructions, angle)
# ===== CONTROLS =====
controls = tk.Frame(root)
controls.pack(side=tk.RIGHT, padx=20)

tk.Label(controls, text="Axiom").pack()
axiom_entry = tk.Entry(controls)
axiom_entry.insert(0, "F")
axiom_entry.pack(pady=5)

tk.Label(controls, text="Rule (F:...)").pack()
rule_entry = tk.Entry(controls)
rule_entry.insert(0, "F:F+F-F+F")
rule_entry.pack(pady=5)
tk.Label(controls, text="Angle").pack()
angle_entry = tk.Entry(controls)
angle_entry.insert(0, "90")
angle_entry.pack(pady=5)

tk.Label(controls, text="Iterations").pack()
iter_entry = tk.Entry(controls)
iter_entry.insert(0, "4")
iter_entry.pack(pady=5)

tk.Button(
    controls,
    text="Generate Fractal",
    command=generate,
    width=18
).pack(pady=15)

# ===== START GUI =====
root.mainloop()
