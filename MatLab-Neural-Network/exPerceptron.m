
x = [0 0 0 1; 1 0 1 1];
t = [0 0 0 1];

%imprime os vetores para serem classificados
plotpv(x,t);

net = perceptron;

%net = newp([-2 2;-2 +2],1);

%net = setwb(net,rand(2,1));
%peantes =  getwb(net);

net = train(net,x,t);

%view(net)

y = net(x);


bias_pesos = getwb(net);
pesos = net.IW{1};
bias = net.b;

%outra forma
wb = formwb(net,net.b,net.IW,net.LW);




