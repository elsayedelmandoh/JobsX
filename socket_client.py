import socket
import json
class Session:
	s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
	def run(self):
		ip = '127.0.0.1'
		port = 4444
		while True:
			try:
				self.s.connect((ip,port))
				break
			except Exception as e:
				print(e)
				#display an error dialog that says (Check Your Internet Connection)
	def send_data(self,data):
		self.s.send(data.encode())
		respond = self.s.recv(2048).decode()
		return respond


if __name__ == '__main__':
	session = Session()
	session.run()
	data = {'Username':'Ahmed','Password':'123','Phone':'010012594321'}
	json_data = json.dumps(data)
	respond = session.send_data(json_data)
	print(respond)
