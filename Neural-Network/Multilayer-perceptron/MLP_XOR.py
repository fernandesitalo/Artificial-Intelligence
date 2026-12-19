from random import seed
from random import random
from math import exp

def initialize_network(n_inputs, n_hidden, n_outputs):
	network = list()
	# gera pesos da camada de entrada para a camade escondida.
	hidden_layer = [ {'weights' : [random() for i in range(n_inputs + 1)] } for i in range(n_hidden) ]
	network.append(hidden_layer)
	
	# gera pesos da camada escondida para a camada de saida.
	output_layer = [ {'weights' : [random() for i in range(n_hidden + 1)] } for i in range(n_outputs) ]
	network.append(output_layer)
	
	return network


def activate(weights, inputs):
	activation = weights[-1] # bias 
	for i in range(len(weights)-1):
		activation += weights[i] * inputs[i]
	return activation


def transfer(activation): 
	# sigmoide
	return 1.0 / (1.0 + exp(-activation))


def forward_propagate(network, row):
	inputs = row
	for layer in network:
		new_inputs = []
		for neuron in layer:
			activation = activate(neuron['weights'], inputs)
			neuron['output'] = transfer(activation)
			new_inputs.append(neuron['output'])
		inputs = new_inputs
	return inputs


def transfer_derivative(output):
	return output * (1.0 - output)



def backward_propagate_error(network, expected):
	for i in reversed(range(len(network))):
		layer = network[i]
		errors = list()
		if i != len(network)-1:
			for j in range(len(layer)):
				error = 0.0
				for neuron in network[i + 1]:
					error += (neuron['weights'][j] * neuron['delta'])
				errors.append(error)
		else:
			for j in range(len(layer)):
				neuron = layer[j]
				errors.append(expected[j] - neuron['output'])
		for j in range(len(layer)):
			neuron = layer[j]
			neuron['delta'] = errors[j] * transfer_derivative(neuron['output'])


def update_weights(network, row, l_rate):
	for i in range(len(network)):
		inputs = row[:-1]
		if i != 0:
			inputs = [neuron['output'] for neuron in network[i - 1]]
		for neuron in network[i]:
			for j in range(len(inputs)):
				neuron['weights'][j] += l_rate * neuron['delta'] * inputs[j]
			neuron['weights'][-1] += l_rate * neuron['delta']



def train_network(network, train, l_rate, eps, n_outputs):
	sum_error = 1
	epoch = 1
	while sum_error > eps:
		sum_error = 0
		for row in train:
			outputs = forward_propagate(network, row)
			expected = [0 for i in range(n_outputs)]
			expected[row[-1]] = 1
			sum_error += sum([(expected[i]-outputs[i])**2 for i in range(len(expected))])
			backward_propagate_error(network, expected)
			update_weights(network, row, l_rate)
		print('>epoch=%d, lrate=%.3f, error=%.3f' % (epoch, l_rate, sum_error))
		epoch += 1

def predict(network, row):
	outputs = forward_propagate(network, row)
	return outputs.index(max(outputs))



if '__main__' == __name__:
	# taxa de aprendizado 		
	taxa_aprendizado = 1
	# quatidade de neuronios na camada escondida
	qtd_neuronios = 10
	# erro toleravel
	eps = 0.001
	
	
	# xor
	dataset = [[0,0,0],[1,1,0],[1,0,1],[0,1,1]]
	
	
	n_inputs = len(dataset[0]) - 1						# quantas entradas 
	n_outputs = len(set([row[-1] for row in dataset])) 	# quantos valores de saida sao esperadas?

	
	# inicializacao da rede
	network = initialize_network(n_inputs, qtd_neuronios , n_outputs)
	
	# treinamento da rede
	train_network(network, dataset, taxa_aprendizado, eps, n_outputs)

	for row in dataset:
		prediction = predict(network, row)
		print('Expected=%d, Got=%d' % (row[-1], prediction))

