import random

NomeBot = 'SabeAqui'
nomeCliente = 'Davi'

PalavrasProibidas = []
with open('PalavrasProibidas.txt') as pp:
	for linha in pp:
		PalavrasProibidas.append(linha.replace('\n', ''))

def saudacoes():
	frases = ['Olá! Como vai?',
	 'Oi, sou SabeAqui e vou te ajudar.',
	 'Como vai?',
	 'Estou pronto para te responder',
	 'Vamos lá começar'
	 ]
	return frases[ random.randint(0, 4) ]

def recebeTexto(txt=''):
	if txt == '':
		texto = input(nomeCliente + ': ')
	else:
		texto = txt
	for palavra in texto:
		if palavra in PalavrasProibidas:
			frases = ['Vamos evitar esse vocabulário', 'Essa palavra não é legal', 'vamos ter uma conversa amigavel😑', 'Que tal não usar essa palavra errada', 'Lava essa boca com sabão😒']
			return frases[random.randint(0, 4)]
	return texto 

def buscarResposta(texto=None):
	if texto == None or texto =='':
		frases = ['Acho que você clicou no enter sem querer', 'Digite algo antes de lançar', 'Você esqueceu de algo']
		return frases[random.randint(0, 2)]

	else:
		texto = texto[0].upper() + texto[1:].strip().lower()

		with open('conhecimento.txt') as c:
			c.seek(0)
			while True:
				linha = c.readline().replace('#C: ', '').strip()
				proxima = c.readline()

				if proxima:
					if texto == linha:
						proxima = proxima.replace('#B: ', '').strip()
						return proxima
				else:
					raise ValurError('Mensagem não encontrada')


		
























































































