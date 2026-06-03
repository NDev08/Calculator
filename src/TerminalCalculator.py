from MathEvalLib_NDev08 import MathEvalLib as Eval


class TerminalCal:
    def __init__(self):
        self.eval = Eval()

    def run(self):
        while True:
            try:
                input_str = input("Enter expression (or 'exit' to quit): ")
                if input_str.lower() == "exit":
                    print("Exiting calculator.")
                    break
                result = self.eval.evaluate(input_str)
                print(f"Result: {result}")
            except Exception as e:
                print(f"Error: {e}")
