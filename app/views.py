# from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import JsonResponse
import json

def index(request):
    """Página de inicio"""
    return render(request, 'index.html')

def cap03_01(request):
    """Capítulo 3.1 - Regresión Lineal"""
    return render(request, 'cap03_01.html')

def ejercicios(request):
    """Página de ejercicios"""
    return render(request, 'ejercicios.html')

def codigo_python(request):
    """Retorna código Python en JSON"""
    codigo = """import numpy as np

class RegresionLinealGD:
    def __init__(self, learning_rate=0.001, iterations=100):
        self.learning_rate = learning_rate
        self.iterations = iterations
        self.omega = 0.0
    
    def entrenar(self, x, T):
        m = len(x)
        for _ in range(self.iterations):
            y_pred = self.omega * x
            error = y_pred - T
            gradiente = (2/m) * np.sum(error * x)
            self.omega = self.omega - self.learning_rate * gradiente
    
    def predecir(self, x):
        return self.omega * x
"""
    return JsonResponse({'codigo': codigo})

def codigo_matlab(request):
    """Retorna código MATLAB en JSON"""
    codigo = """function omega = regresion_lineal_gd(x, T, lr, iters)
    omega = 0;
    m = length(x);
    
    for i = 1:iters
        y_pred = omega * x;
        error = y_pred - T;
        gradiente = (2/m) * sum(error .* x);
        omega = omega - lr * gradiente;
    end
end"""
    return JsonResponse({'codigo': codigo})

def codigo_cpp(request):
    """Retorna código C++ en JSON"""
    codigo = """#include <vector>
#include <cmath>

class RegresionLinealGD {
private:
    double omega;
    double learning_rate;
    
public:
    RegresionLinealGD(double lr = 0.001) : omega(0.0), learning_rate(lr) {}
    
    void entrenar(const std::vector<double>& x, const std::vector<double>& T, int iterations) {
        int m = x.size();
        for (int iter = 0; iter < iterations; ++iter) {
            double gradiente = 0.0;
            for (int i = 0; i < m; ++i) {
                double error = omega * x[i] - T[i];
                gradiente += error * x[i];
            }
            gradiente *= (2.0 / m);
            omega = omega - learning_rate * gradiente;
        }
    }
    
    double predecir(double x) const {
        return omega * x;
    }
};"""
    return JsonResponse({'codigo': codigo})