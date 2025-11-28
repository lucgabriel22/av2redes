# Importa o módulo socket
from socket import *
import sys # Necessário para encerrar o programa

# Cria o socket TCP (orientado à conexão)
serverSocket = socket(AF_INET, SOCK_STREAM)

# Prepara o socket do servidor
#Fill in start
serverPort = 6789 # Definimos uma porta (deve ser > 1024 para não exigir permissões de admin)
serverSocket.bind(('', serverPort)) # Associa o socket ao endereço (todos as interfaces) e porta
serverSocket.listen(1) # Começa a escutar requisições TCP (1 é o tamanho da fila)
#Fill in end

while True:
    # Estabelece a conexão
    print('Ready to serve...')
    
    # O accept() bloqueia a execução até receber uma conexão, retornando um novo socket
    connectionSocket, addr = serverSocket.accept() #Fill in start #Fill in end
    
    try:
        # Recebe a mensagem do cliente (requisição HTTP)
        # Recebemos até 1024 bytes e decodificamos de bytes para string
        message = connectionSocket.recv(1024).decode() #Fill in start #Fill in end
        
        # Se a mensagem estiver vazia (às vezes ocorre), evitamos erro
        if not message:
            connectionSocket.close()
            continue

        filename = message.split()[1]
        f = open(filename[1:]) # O [1:] remove a barra inicial "/" do nome do arquivo
        
        # Lê todo o conteúdo do arquivo
        outputdata = f.read() #Fill in start #Fill in end
        
        # Envia a linha de status do cabeçalho HTTP
        #Fill in start
        # É obrigatório enviar \r\n\r\n ao final do cabeçalho para separar do corpo
        header = "HTTP/1.1 200 OK\r\n\r\n"
        connectionSocket.send(header.encode())
        #Fill in end
        
        # Envia o conteúdo do arquivo ao cliente
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
        connectionSocket.send("\r\n".encode())
        
        # Fecha a conexão com o cliente
        connectionSocket.close()
        
    except IOError:
        # Envia mensagem de erro 404 se o arquivo não for encontrado
        #Fill in start
        header_error = "HTTP/1.1 404 Not Found\r\n\r\n"
        body_error = "<html><head></head><body><h1>404 Not Found</h1></body></html>\r\n"
        
        connectionSocket.send(header_error.encode())
        connectionSocket.send(body_error.encode())
        #Fill in end
        
        # Fecha o socket do cliente
        #Fill in start
        connectionSocket.close()
        #Fill in end

serverSocket.close()
sys.exit() # Encerra o programa