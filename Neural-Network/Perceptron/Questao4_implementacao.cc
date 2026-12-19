#include <bits/stdc++.h>
using namespace std;

int f(double y){
	return (y>0);
}

int x1[] = {1,1,0,0};
int x2[] = {1,0,1,0};

int fy1[] = {0,0,1,1};
int fy2[] = {1,0,1,0};

			
double w[] = {0,0,0,0,0,0};
// 0 -> 11
// 1 -> 12
// 2 -> b1
// 3 -> 21
// 4 -> 22 
// 5 -> b2

void in(int a,int b){
	cout << "y1 = " << f(w[0]*a+w[3]*b) << "  f2 = " << f(w[1]*a+w[4]*b) << '\n'; 
}

int main(){
	
	//perceptron
	
	double taxa = 0.2;
	
	int sum_erro = 1; // soma do modulo do erro
	while(sum_erro != 0){
		cout << "here\n";
		sum_erro = 0;
		for(int i = 0 ; i < 4 ; ++i){
			double fy1_calc = f(w[0]*x1[i] + w[3] * x2[i]);
			double fy2_calc = f(w[4]*x2[i] + w[1] * x1[i]);
			
			double erro1 = fy1[i] - fy1_calc;
			double erro2 = fy2[i] - fy2_calc;
			sum_erro += abs(erro1) + abs(erro2);
			
			w[0] = w[0] + (taxa*erro1*x1[i]);
			w[1] = w[1] + (taxa*erro2*x1[i]);
			w[3] = w[3] + (taxa*erro1*x2[i]);
			w[4] = w[4] + (taxa*erro2*x2[i]);
		}
	}
	
	in(1,1);
	in(1,0);
	in(0,1);
	in(0,0);
	
	cout << "\n\nw11= " << w[0] << '\n'; // -2 
	cout << "w12= " << w[1] << '\n'; // 0
	//~ cout << "wb1= " << w[2] << '\n'; // 1
	cout << "w21= " << w[3] << '\n'; // 1
	cout << "w22= " << w[4] << '\n'; // 1
	//~ cout << "wb2= " << w[5] << '\n'; // 0
	
	return 0;
}
