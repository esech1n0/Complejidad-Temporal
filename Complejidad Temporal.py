import time
import random
import matplotlib.pyplot as plt
import tkinter as tk

N_Min = 0
N_Max = 0
incremento = 0
tamanio = []
tiempos_burbuja = []
tiempos_merge = []
tiempos_quick = []

def generar(n):
    return [random.randint(0, 10000) for _ in range(n)]

def bubble_sort(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n-i-1):
            if lista[j] > lista[j+1]:
                lista[j], lista[j+1] = lista[j+1], lista[j]

def merge_sort(lista):
    if len(lista) > 1:
        mid = len(lista) // 2
        L = lista[:mid]
        R = lista[mid:]
        
        merge_sort(L)
        merge_sort(R)
        
        i = j = k = 0
        
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                lista[k] = L[i]
                i += 1
            else:
                lista[k] = R[j]
                j += 1
            k += 1
            
        while i < len(L):
            lista[k] = L[i]
            i += 1
            k += 1
            
        while j < len(R):
            lista[k] = R[j]
            j += 1
            k += 1
            
def quick_sort(lista):
    if len(lista) <= 1:
        return lista
    else:
        pivot = lista[len(lista) // 2]
        left = [x for x in lista if x < pivot]
        middle = [x for x in lista if x == pivot]
        right = [x for x in lista if x > pivot]
        return quick_sort(left) + middle + quick_sort(right)
    
def medir_tiempo(lista, algoritmo):
    inicio = time.time()
    if algoritmo == quick_sort:
        algoritmo(lista)
    else:
        algoritmo(lista)
    fin = time.time()
    return fin - inicio

def calcular():
    global N_Min, N_Max, incremento
    global tamanio, tiempos_burbuja, tiempos_merge, tiempos_quick
    
    tamanio.clear()
    tiempos_burbuja.clear()
    tiempos_merge.clear()
    tiempos_quick.clear()
    N_Min = int(entry_min.get())
    N_Max = int(entry_max.get())
    incremento = int(entry_incremento.get())
    
    print("\n Tamaño | Burbuja (s) | Merge (s) | Quick (s) ")
    print("---------------------------------------------------")
    for n in range(N_Min, N_Max + 1, incremento):
        lista = generar(n)
        
        lista_burbuja = lista.copy()
        lista_merge = lista.copy()
        lista_quick = lista.copy()
        
        tiempo_burbuja = medir_tiempo(lista_burbuja, bubble_sort)
        tiempo_merge = medir_tiempo(lista_merge, merge_sort)
        tiempo_quick = medir_tiempo(lista_quick, quick_sort)
        
        tamanio.append(n)
        tiempos_burbuja.append(tiempo_burbuja)
        tiempos_merge.append(tiempo_merge)
        tiempos_quick.append(tiempo_quick)
        
        print(f" {n:6d} | {tiempo_burbuja:.4f} | {tiempo_merge:.4f} | {tiempo_quick:.4f} ")
        
def graficar():
    plt.plot(tamanio, tiempos_burbuja, marker='o', color='blue', label='Burbuja O(n^2)')
    plt.plot(tamanio, tiempos_merge, marker='o', color='green', label='Merge O(n log n)')
    plt.plot(tamanio, tiempos_quick, marker='o', color='red', label='Quick O(n log n)')
    plt.title('Comparación de algoritmos de ordenamiento')
    plt.xlabel('Tamaño de la lista (N)')
    plt.ylabel('Tiempo (s)')
    plt.legend()
    plt.grid(True)
    plt.show()
    
ventana = tk.Tk()
ventana.title("Comparación de Algoritmos de Ordenamiento")
ventana.geometry("600x400")
ventana.configure(bg="#FFFFFF")

tk.Label(ventana, text="Tamaño Mínimo (N_Min):").pack()
entry_min = tk.Entry(ventana)
entry_min.pack()

tk.Label(ventana, text="Tamaño Máximo (N_Max):").pack()
entry_max = tk.Entry(ventana)
entry_max.pack()

tk.Label(ventana, text="Incremento:").pack()
entry_incremento = tk.Entry(ventana)
entry_incremento.pack()

tk.Button(ventana, text="Calcular", command=calcular).pack(pady=10)
tk.Button(ventana, text="Graficar", command=graficar).pack(pady=5)

ventana.mainloop()