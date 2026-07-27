class StreamParser:

    def __init__(self):
        self.buffer = ""
        self.in_code = False

    def feed(self, chunk):

        self.buffer += chunk
        events = []

        while True:

            if not self.in_code:

                pos = self.buffer.find("```")

                if pos == -1:

                    if self.buffer:
                        events.append(("text", self.buffer))
                        self.buffer = ""

                    break

                if pos > 0:
                    events.append(("text", self.buffer[:pos]))

                self.buffer = self.buffer[pos + 3:]

                lang_end = self.buffer.find("\n")

                if lang_end == -1:
                    break

                language = self.buffer[:lang_end].strip()

                if not language:
                    language = "text"

                events.append(("code_start", language))

                self.buffer = self.buffer[lang_end + 1:]

                self.in_code = True

            else:

                pos = self.buffer.find("```")

                if pos == -1:
                    break

                code = self.buffer[:pos]

                events.append(("code_chunk", code))
                events.append(("code_end", None))

                self.buffer = self.buffer[pos + 3:]

                self.in_code = False

        return events