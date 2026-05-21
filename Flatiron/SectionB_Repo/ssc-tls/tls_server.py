import ssl, socket

HOST = ""
PORT = 0

def main():
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.load_cert_chain(certfile="cert.pem", keyfile="key.pem")
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen(5)
        print(f"[+] Listening on {HOST}:{PORT}")
        
        while True:
            client, addr = s.accept()
            print(f"[+] TCP from {addr}")
            
            try:
                with ctx.wrap_socket(client, server_side=True) as tls:
                    print(f"[+] TLS Established: {tls.version()} {tls.cipher()}")
            except Exception as e:
                print(f"[-] TLS error: {e!r}")

if __name__ == "__main__":
    main()