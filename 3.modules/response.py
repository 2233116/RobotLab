class Response:
    def __init__(self,body,state):
        self.body = body
        self.state = state
    def send_response(self,client):
        body_bytes = self.body.encode()
        content_length = len(body_bytes)
        response = (
                    f"HTTP/1.1 {self.state}\r\n"
                    "Content-Type: text/plain;charset=utf-8\r\n"
                    f"Content-Length: {content_length}\r\n"
                    "Connection: close\r\n"
                    "\r\n"
                    ).encode() + body_bytes
        client.send(response)
        
