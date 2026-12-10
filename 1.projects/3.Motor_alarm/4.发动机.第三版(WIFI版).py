import network
from socket import socket
import json
from response import Response
response_1 = Response("你好","200 OK")
response_2 = Response("content_length非法输入","400 Bad Request")
response_3 = Response("content_length错误长度","400 Bad Request")
response_4 = Response("缺少content_length","400 Bad Request")
response_5 = Response("错误JSON","400 Bad Request")
response_6 = Response("非法字典","400 Bad Request")
response_7 = Response("非法参数","400 Bad Request")
response_8 = Response("处理成功","200 OK")
response_9 = Response("缺少字段","400 Bad Request")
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
        response_1.send_response(client)
        client.close()
    elif method == b"POST" and path == b"/control":
        for line_1 in headers:
            if line_1.startswith(b"Content-Length:"):
                try:
                    content_length = int(line_1.split(b":")[1])
                except ValueError:
                    response_2.send_response(client)
                    client.close()
                    received_3 = False
                    break
                if content_length < 0 or content_length > 256:
                    response_3.send_response(client)
                    client.close()
                    received_3 = False
                    break
                received_2 = True
                break
        if not received_3:
            continue
        if not received_2:
            response_4.send_response(client)
            client.close()
            continue
        body_1 = body_1 + request_1.split(b"\r\n\r\n")[1]
        if len(body_1) > content_length :
            body_1 = body_1[:content_length]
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
            response_5.send_response(client)
            client.close()
            continue
        if type(control) is not dict:
            response_6.send_response(client)
            client.close()
            continue
        if "forward" in control and "turn" in control:
            forward = control["forward"]
            turn = control["turn"]
            if type(forward) is not int or type(turn) is not int or -100 > forward or forward > 100 or -100 > turn or turn > 100:
                response_7.send_response(client)
                client.close()
                continue
            response_8.send_response(client)
        else:
            response_9.send_response(client)
            client.close()
            continue
        client.close()
    else:
        client.close()