import base64


def decode_body(data):
    try:
        if not data:
            return ""

        decoded = base64.urlsafe_b64decode(
            data + "=" * (-len(data) % 4)
            )

        return decoded.decode("utf-8", errors="replace")

    except Exception as e:
        print(f"An Exception Occurred in decode_body due to {e}")

    return ""


def process_part(part, plain_text, html_text):
    try:
        stack = [part]

        while stack:

            current_part = stack.pop()

            # Skip attachments
            filename = current_part.get("filename", "")

            headers = {
                header.get("name", "").lower(): header.get("value", "")
                for header in current_part.get("headers", [])
            }

            disposition = headers.get("content-disposition", "")

            if filename or disposition.lower().startswith("attachment"):
                continue

            mime_type = current_part.get("mimeType", "")
            body_data = current_part.get("body", {}).get("data")

            if body_data:
                content = decode_body(body_data)

                if mime_type == "text/plain":
                    plain_text.append(content)

                elif mime_type == "text/html":
                    html_text.append(content)

            children = current_part.get("parts", [])

            stack.extend(reversed(children))

    except Exception as e:
        print(f"An Exception Occurred in process_part due to {e}")


def extract_email_body(payload):

    plain_text = []
    html_text = []

    process_part(payload, plain_text, html_text)

    return {
        "plain_text": "\n".join(plain_text),
        "html": "\n".join(html_text)
    }