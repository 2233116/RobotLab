import network
from socket import socket
import json
ap = network.WLAN(network.AP_IF)
server = socket()
ap.config(essid = "RobotLab_Car",password = "88888888",authmode = network.AUTH_WPA_WPA2_PSK)
ap.active(True)
print(ap.ifconfig())
server.bind(("0.0.0.0",80))
server.listen(1)
while True:
    body_1 = b""
    received_1 = True
    received_2 = False
    received_3 = True
    client,addr = server.accept()
    data_1 = client.recv(1024)
    if data_1 == b"":
        client.close()
        continue
    request_1 = data_1
    while b"\r\n\r\n" not in request_1:
        data_3 = client.recv(1024)
        if not data_3:
            received_1 = False
            break
        request_1 += data_3
    if not received_1:
        client.close()
        continue
    headers = request_1.split(b"\r\n")
    request_line = headers[0]
    try:
        method = request_line.split(b" ")[0]
        path = request_line.split(b" ")[1]
    except (IndexError,ValueError):
        client.close()
        continue
    if method == b"GET" and path == b"/":
        body = "你好"
        body_bytes = body.encode()
        content_length_2 = len(body_bytes)
        response = (
                        "HTTP/1.1 200 OK\r\n"
                        "Content-Type: text/plain;charset=utf-8\r\n"
                        f"Content-Length: {content_length_2}\r\n"
                        "Connection: close\r\n"
                        "\r\n"
                    ).encode() + body_bytes
        client.send(response)
        client.close()
    elif method == b"POST" and path == b"/control":
        for line_1 in headers:
            if line_1.startswith(b"Content-Length:"):
                try:
                    content_length = int(line_1.split(b":")[1])
                except ValueError:
                    body = "content_length非法输入"
                    body_bytes = body.encode()
                    content_length_2 = len(body_bytes)
                    response = (
                                    "HTTP/1.1 400 Bad Request\r\n"
                                    "Content-Type: text/plain;charset=utf-8\r\n"
                                    f"Content-Length: {content_length_2}\r\n"
                                    "Connection: close\r\n"
                                    "\r\n"
                                ).encode() + body_bytes
                    client.send(response)
                    client.close()
                    received_3 = False
                    break
                if content_length < 0 or content_length > 256:
                    body = "content_length错误长度"
                    body_bytes = body.encode()
                    content_length_2 = len(body_bytes)
                    response = (
                                    "HTTP/1.1 400 Bad Request\r\n"
                                    "Content-Type: text/plain;charset=utf-8\r\n"
                                    f"Content-Length: {content_length_2}\r\n"
                                    "Connection: close\r\n"
                                    "\r\n"
                                ).encode() + body_bytes
                    client.send(response)
                    client.close()
                    received_3 = False
                    break
                received_2 = True
                break
        if not received_3:
            continue
        if not received_2:
            body = "缺少content_length"
            body_bytes = body.encode()
            content_length_2 = len(body_bytes)
            response = (
                            "HTTP/1.1 400 Bad Request\r\n"
                            "Content-Type: text/plain;charset=utf-8\r\n"
                            f"Content-Length: {content_length_2}\r\n"
                            "Connection: close\r\n"
                            "\r\n"
                        ).encode() + body_bytes
            client.send(response)
            client.close()
            continue
        body_1 = body_1 + request_1.split(b"\r\n\r\n")[1]
        while len(body_1) < content_length:
            remaining = content_length - len(body_1)
            data_2 = client.recv(remaining)
            if not data_2:
                received_1 = False
                break
            body_1 += data_2
        if not received_1:
            client.close()
            continue
        try:
            control = json.loads(body_1.decode())
        except ValueError:
            body = "错误JSON"
            body_bytes = body.encode()
            content_length_2 = len(body_bytes)
            response = (
                            "HTTP/1.1 400 Bad Request\r\n"
                            "Content-Type: text/plain;charset=utf-8\r\n"
                            f"Content-Length: {content_length_2}\r\n"
                            "Connection: close\r\n"
                            "\r\n"
                        ).encode() + body_bytes
            client.send(response)
            client.close()
            continue
        if type(control) is not dict:
            body = "非法字典"
            body_bytes = body.encode()
            content_length_2 = len(body_bytes)
            response = (
                            "HTTP/1.1 400 Bad Request\r\n"
                            "Content-Type: text/plain;charset=utf-8\r\n"
                            f"Content-Length: {content_length_2}\r\n"
                            "Connection: close\r\n"
                            "\r\n"
                        ).encode() + body_bytes
            client.send(response)
            client.close()
            continue
        if "forward" in control and "turn" in control:
            forward = control["forward"]
            turn = control["turn"]
            if type(forward) is not int or type(turn) is not int or -100 > forward or forward > 100 or -100 > turn or turn > 100:
                body = "非法参数"
                body_bytes = body.encode()
                content_length_2 = len(body_bytes)
                response = (
                                "HTTP/1.1 400 Bad Request\r\n"
                                "Content-Type: text/plain;charset=utf-8\r\n"
                                f"Content-Length: {content_length_2}\r\n"
                                "Connection: close\r\n"
                                "\r\n"
                            ).encode() + body_bytes
                client.send(response)
                client.close()
                continue
            body = "处理成功"
            body_bytes = body.encode()
            content_length_2 = len(body_bytes)
            response = (
                            "HTTP/1.1 200 OK\r\n"
                            "Content-Type: text/plain;charset=utf-8\r\n"
                            f"Content-Length: {content_length_2}\r\n"
                            "Connection: close\r\n"
                            "\r\n"
                        ).encode() + body_bytes
            client.send(response)
        else:
            body = "缺少字段"
            body_bytes = body.encode()
            content_length_2 = len(body_bytes)
            response = (
                            "HTTP/1.1 400 Bad Request\r\n"
                            "Content-Type: text/plain;charset=utf-8\r\n"
                            f"Content-Length: {content_length_2}\r\n"
                            "Connection: close\r\n"
                            "\r\n"
                        ).encode() + body_bytes
            client.send(response)
            client.close()
            continue
        client.close()
    else:
        client.close()