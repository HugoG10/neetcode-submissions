class TextProcessor:
    # Implement method overloading for format_text method
    def format_text(self, text1: str, text2="" ) -> str:
        if text1 and text2 == "":
            return text1.upper()
        elif text1 and text2 != "":
            return text1 + text2



# Don't modify the code below
processor = TextProcessor()
print(processor.format_text("hello"))
print(processor.format_text("hello", "world"))
