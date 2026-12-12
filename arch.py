"""Builds the two inline-SVG architecture diagrams (wide for desktop, tall for phones)."""


def box(x, y, w, h, title, sub="", kind="", icon=""):
    cls = "an" + (f" an--{kind}" if kind else "")
    cx = x + w / 2
    if sub:
        ty, sy = y + h / 2 - 4, y + h / 2 + 15
        text = f'<text class="t1" x="{cx}" y="{ty}">{title}</text><text class="t2" x="{cx}" y="{sy}">{sub}</text>'
    else:
        text = f'<text class="t1" x="{cx}" y="{y + h / 2 + 5}">{title}</text>'
    return f'<g class="{cls}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/>{text}</g>'


def chip(x, y, w, h, label):
    return f'<g class="ac"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}"/><text x="{x + w / 2}" y="{y + h / 2 + 5}">{label}</text></g>'


def arrow(x1, y1, x2, y2, label="", lx=None, ly=None, anchor="middle"):
    line = f'<line class="aa" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#ah-{{id}})"/>'
    if label:
        lx = (x1 + x2) / 2 + 10 if lx is None else lx
        ly = (y1 + y2) / 2 + 4 if ly is None else ly
        line += f'<text class="al" x="{lx}" y="{ly}" text-anchor="{anchor}">{label}</text>'
    return line


def defs(i):
    return (f'<defs><marker id="ah-{i}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0 10 5 0 10z" class="ah"/></marker></defs>')


def wide():
    p = [defs("w")]
    # top row
    p.append(box(20, 30, 240, 84, "Guide character", "Unity 3D (Android) · 2D (web)", "soft"))
    p.append(box(380, 30, 240, 84, "Flutter app", "Android and web", "accent"))
    p.append(box(740, 30, 240, 84, "AWS Cognito", "Accounts", "aws"))
    p.append(arrow(378, 72, 264, 72, "audio + timing marks", 321, 62))
    p.append(arrow(622, 72, 736, 72, "sign up / sign in", 679, 62))
    # spine
    p.append(arrow(500, 116, 500, 176, "HTTPS requests", 512, 150, "start"))
    p.append(box(380, 180, 240, 64, "Amazon CloudFront", "HTTPS", "aws"))
    p.append(arrow(500, 246, 500, 300, "forwards to origin", 512, 277, "start"))
    # server
    p.append('<g class="an an--server"><rect x="60" y="304" width="880" height="122" rx="18"/>'
             '<text class="t1" x="500" y="336">Flask server on Amazon EC2</text></g>')
    chips = [(85, "/predict"), (295, "/chat"), (505, "/audio"), (715, "/visits")]
    for x, l in chips:
        p.append(chip(x, 360, 200, 40, l))
    # bottom row
    bottoms = [("EfficientNet-B3", "PyTorch model on the server", "soft"), ("Amazon Bedrock", "Claude Haiku 4.5 (chatbot)", "aws"),
               ("Amazon Polly", "Voices + lip-sync timing", "aws"), ("Amazon DynamoDB", "Visit history", "aws")]
    labels = ["classify photo", "question + facts", "text to speech", "read / write"]
    for (x, _), (t, s, k), lab in zip(chips, bottoms, labels):
        cx = x + 100
        p.append(arrow(cx, 402, cx, 486, lab, cx + 10, 450, "start"))
        p.append(box(x, 490, 200, 80, t, s, k))
    body = "".join(p).replace("{id}", "w")
    return (f'<svg class="arch-svg arch-svg--wide" viewBox="0 0 1000 590" role="img" aria-labelledby="arch-t arch-d">'
            f'<title id="arch-t">Monuverse system architecture</title>'
            f'<desc id="arch-d">The Flutter app signs in with AWS Cognito and sends HTTPS requests through Amazon CloudFront to a Flask server on Amazon EC2. '
            f'The server has four endpoints: /predict runs the EfficientNet-B3 model, /chat calls Amazon Bedrock with Claude Haiku 4.5, '
            f'/audio calls Amazon Polly for voices with timing marks, and /visits reads and writes Amazon DynamoDB. '
            f'The app plays the audio through the guide character: a Unity 3D character on Android and a 2D portrait on the web.</desc>{body}</svg>')


def tall():
    p = [defs("t")]
    p.append(box(8, 16, 164, 72, "Guide character", "Unity 3D · 2D web", "soft"))
    p.append(box(188, 16, 164, 72, "AWS Cognito", "Accounts", "aws"))
    p.append(box(70, 146, 220, 72, "Flutter app", "Android and web", "accent"))
    p.append(arrow(130, 144, 96, 92, "audio + timing", 18, 124, "start"))
    p.append(arrow(230, 144, 264, 92, "sign in", 342, 124, "end"))
    p.append(arrow(180, 220, 180, 270, "HTTPS requests", 192, 250, "start"))
    p.append(box(70, 274, 220, 60, "Amazon CloudFront", "HTTPS", "aws"))
    p.append(arrow(180, 336, 180, 380, "forwards to origin", 192, 362, "start"))
    p.append('<g class="an an--server"><rect x="6" y="384" width="348" height="396" rx="18"/>'
             '<text class="t1" x="180" y="414">Flask server on Amazon EC2</text></g>')
    rows = [("/predict", "EfficientNet-B3", "PyTorch model", "soft"), ("/chat", "Amazon Bedrock", "Claude Haiku 4.5", "aws"),
            ("/audio", "Amazon Polly", "Voices + timing", "aws"), ("/visits", "DynamoDB", "Visit history", "aws")]
    for i, (c, t, s, k) in enumerate(rows):
        y = 436 + i * 84
        p.append(chip(18, y + 12, 104, 40, c))
        p.append(arrow(124, y + 32, 160, y + 32))
        p.append(box(164, y, 178, 64, t, s, k))
    body = "".join(p).replace("{id}", "t")
    return (f'<svg class="arch-svg arch-svg--tall" viewBox="0 0 360 792" role="img" aria-labelledby="arch-tt arch-td">'
            f'<title id="arch-tt">Monuverse system architecture</title>'
            f'<desc id="arch-td">Same diagram, stacked for small screens: app, Cognito and guide; CloudFront; Flask server on EC2 with /predict, /chat, /audio and /visits '
            f'connected to the EfficientNet-B3 model, Amazon Bedrock, Amazon Polly and DynamoDB.</desc>{body}</svg>')


def arch():
    return wide() + tall()
