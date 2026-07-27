import re


def parse_markdown(text: str):
    """
    Döndürür:

    [
        ("text", "Merhaba"),
        ("code", "python", "print('Hello')"),
        ("text", "Devam")
    ]
    """

    pattern = r"```(\w+)?\n(.*?)```"

    result = []

    last = 0

    for match in re.finditer(pattern, text, re.DOTALL):

        start, end = match.span()

        if start > last:
            result.append(
                (
                    "text",
                    text[last:start]
                )
            )

        language = match.group(1) or "Text"

        code = match.group(2).rstrip()

        result.append(
            (
                "code",
                language,
                code
            )
        )

        last = end

    if last < len(text):
        result.append(
            (
                "text",
                text[last:]
            )
        )

    return result