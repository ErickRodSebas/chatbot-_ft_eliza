import asyncio, socket
import websockets

TCP_HOST, TCP_PORT = "127.0.0.1", 12345
WS_HOST, WS_PORT   = "127.0.0.1", 12346  # Debe coincidir con tu index.html

async def handler(websocket):
    # Socket TCP al servidor del bot
    tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    tcp.connect((TCP_HOST, TCP_PORT))
    tcp.setblocking(False)  # ← NO bloqueante para usar sock_recv/sock_sendall

    loop = asyncio.get_running_loop()

    async def ws_to_tcp():
        async for msg in websocket:
            # enviar al TCP (awaitable con sock_sendall)
            await loop.sock_sendall(tcp, msg.encode("utf-8"))

    async def tcp_to_ws():
        while True:
            data = await loop.sock_recv(tcp, 1024)  # ← evita WinError 10035
            if not data:
                break
            await websocket.send(data.decode("utf-8"))

    try:
        await asyncio.gather(ws_to_tcp(), tcp_to_ws())
    finally:
        tcp.close()

async def main():
    async with websockets.serve(handler, WS_HOST, WS_PORT):
        print(f"WS bridge en ws://{WS_HOST}:{WS_PORT} → TCP {TCP_HOST}:{TCP_PORT}")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
