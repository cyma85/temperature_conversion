# app.py
import gradio as gr

def _to_celsius(value: float, from_unit: str) -> float:
    if from_unit == "C":
        return value
    if from_unit == "F":
        return (value - 32) * 5.0 / 9.0
    if from_unit == "K":
        return value - 273.15
    raise ValueError("Unknown from_unit")

def _from_celsius(celsius: float, to_unit: str) -> float:
    if to_unit == "C":
        return celsius
    if to_unit == "F":
        return celsius * 9.0 / 5.0 + 32
    if to_unit == "K":
        return celsius + 273.15
    raise ValueError("Unknown to_unit")

def convert_temperature(value, from_label, to_label, history):
    """
    value: numeric input
    from_label, to_label: "Celsius (C)", "Fahrenheit (F)", "Kelvin (K)"
    history: previous history string (gr.State)
    """
    # Map verbose labels to short codes
    label_map = {
        "Celsius (C)": "C",
        "Fahrenheit (F)": "F",
        "Kelvin (K)": "K"
    }

    # Input validation
    if value is None:
        return "❗ Enter a numeric temperature", history, history
    try:
        v = float(value)
    except Exception:
        return "❗ Invalid number", history, history

    from_unit = label_map[from_label]
    to_unit = label_map[to_label]

    # Do conversion
    c = _to_celsius(v, from_unit)
    out_val = _from_celsius(c, to_unit)
    out_val_rounded = round(out_val, 6)  # keep reasonable precision

    # Prepare output strings
    result_str = f"{out_val_rounded} {to_unit}"
    new_entry = f"{v} {from_unit} → {out_val_rounded} {to_unit}"
    new_history = new_entry + ("\n" + history if history else "")

    return result_str, new_history, new_history


def reset_history():
    return "", ""


with gr.Blocks(title="Temperature Converter") as demo:
    gr.Markdown("# 🌡️ Temperature Converter")
    gr.Markdown("Convert between Celsius, Fahrenheit and Kelvin. Enter a value, select units, and click **Convert**.")

    with gr.Row():
        with gr.Column(scale=1):
            temp_input = gr.Number(label="Temperature value", value=0.0, interactive=True)
            from_unit = gr.Radio(
                choices=["Celsius (C)", "Fahrenheit (F)", "Kelvin (K)"],
                value="Celsius (C)",
                label="From unit"
            )
            to_unit = gr.Radio(
                choices=["Celsius (C)", "Fahrenheit (F)", "Kelvin (K)"],
                value="Fahrenheit (F)",
                label="To unit"
            )
            convert_btn = gr.Button("Convert")
            clear_btn = gr.Button("Clear history")
        with gr.Column(scale=1):
            result_box = gr.Textbox(label="Converted temperature", interactive=False)
            history_box = gr.Textbox(label="Conversion history (latest first)", interactive=False, lines=8)

    # A state to hold history (string)
    history_state = gr.State(value="")

    # Wire buttons
    convert_btn.click(
        fn=convert_temperature,
        inputs=[temp_input, from_unit, to_unit, history_state],
        outputs=[result_box, history_box, history_state]
    )

    clear_btn.click(
        fn=reset_history,
        inputs=[],
        outputs=[history_box, history_state]
    )

if __name__ == "__main__":
    # Locally: demo.launch()
    demo.launch()
