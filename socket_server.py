import socket
import threading
import json
class Server:
	server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
	def runsocket(self):
		self.ip = '127.0.0.1'
		self.port = 4444
		self.server.bind((self.ip,self.port))
		self.server.listen()
	def recvconnection(self):
		conn,addr = self.server.accept()
		return conn,addr
	def client(self,conn,addr):
		client_data = conn.recv(2048).decode()
		clear_data = json.loads(client_data)
		if clear_data['Phone']:
			#that means he is registering
			reply = self,register() #you should make a method that register and return with a reply
			if self.send_data(reply,conn):
				pass
			else:
				conn.close()
		else:
			#that means he is logging in
			reply = self.login() #you should make a method that login and return with a reply
			if self.send_data(reply,conn):
				pass
			else:
				conn.close()
	def send_data(self,data,conn):
		self.data_send = data
		self.conn = conn
		try:
			self.conn.send(self.data_send.encode())
			return True
		except:
			return False
if __name__ == '__main__':
	session = Server()
	session.runsocket()
	while True:
		conn,addr = session.recvconnection()
		th = threading.Thread(target=session.client,args=(conn,addr)).start()
