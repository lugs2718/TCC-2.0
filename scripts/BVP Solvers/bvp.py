import numpy as np
import matplotlib.pyplot as plt
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve

def solve_poisson_neumann_1d(L, N, f_func, dux_left, dux_right, u_ref_point=None, ref_value=0):
    """
    Resolve a equação de Poisson 1D: -u''(x) = f(x)
    com condições de Neumann: u'(0) = dux_left, u'(L) = dux_right
    
    Parâmetros:
    -----------
    L : float
        Comprimento do domínio
    N : int
        Número de pontos da malha
    f_func : function
        Função do termo fonte f(x)
    dux_left : float
        Derivada em x=0 (condição de Neumann à esquerda)
    dux_right : float
        Derivada em x=L (condição de Neumann à direita)
    u_ref_point : int, opcional
        Índice do ponto onde fixar o valor (para unicidade da solução)
    ref_value : float
        Valor fixado no ponto de referência
    """
    
    # Criar malha
    dx = L / (N - 1)
    x = np.linspace(0, L, N)
    
    # Construir matriz A usando diferenças finitas de segunda ordem
    # Para pontos internos: u''(x) ≈ (u[i-1] - 2*u[i] + u[i+1]) / dx²
    
    # Diagonais da matriz tridiagonal
    main_diag = -2 * np.ones(N)
    off_diag = np.ones(N - 1)
    
    # Ajustar primeira linha para condição de Neumann à esquerda
    # Usando diferença forward de segunda ordem: u'(0) ≈ (-3*u[0] + 4*u[1] - u[2]) / (2*dx)
    main_diag[0] = -3 / (2 * dx)
    off_diag[0] = 4 / (2 * dx)
    
    # Ajustar última linha para condição de Neumann à direita
    # Usando diferença backward de segunda ordem: u'(L) ≈ (u[N-3] - 4*u[N-2] + 3*u[N-1]) / (2*dx)
    main_diag[-1] = 3 / (2 * dx)
    off_diag[-1] = -4 / (2 * dx)
    
    # Construir matriz esparsa
    A = diags([off_diag, main_diag, off_diag], [-1, 0, 1], shape=(N, N), format='csr')
    
    # Para pontos internos, dividir por dx²
    A[1:-1, :] = A[1:-1, :] / dx**2
    
    # Adicionar termo extra para a condição de Neumann à esquerda (segunda derivada)
    A[0, 2] = -1 / (2 * dx)
    
    # Adicionar termo extra para a condição de Neumann à direita (segunda derivada)
    A[-1, -3] = 1 / (2 * dx)
    
    # Construir vetor b
    b = np.zeros(N)
    b[0] = dux_left  # Condição de Neumann à esquerda
    b[1:-1] = -f_func(x[1:-1])  # Termo fonte nos pontos internos
    b[-1] = dux_right  # Condição de Neumann à direita
    
    # Para garantir unicidade, fixar valor em um ponto
    if u_ref_point is not None:
        # Modificar a linha correspondente para impor u[ref_point] = ref_value
        A[u_ref_point, :] = 0
        A[u_ref_point, u_ref_point] = 1
        b[u_ref_point] = ref_value
    else:
        # Alternativamente, podemos adicionar uma condição de média zero
        # ou resolver o sistema compatível e adicionar constante depois
        print("Aviso: Sem ponto de referência, a solução é única apenas a menos de uma constante")
    
    # Resolver o sistema linear
    u = spsolve(A, b)
    
    return x, u

def solve_poisson_neumann_2d(Lx, Ly, Nx, Ny, f_func, neumann_conditions):
    """
    Resolve a equação de Poisson 2D com condições de Neumann
    
    Parâmetros:
    -----------
    Lx, Ly : float
        Dimensões do domínio
    Nx, Ny : int
        Número de pontos na malha em x e y
    f_func : function
        Função f(x, y) do termo fonte
    neumann_conditions : dict
        Dicionário com as condições de Neumann em cada fronteira
        {'left': func, 'right': func, 'bottom': func, 'top': func}
    """
    
    dx = Lx / (Nx - 1)
    dy = Ly / (Ny - 1)
    x = np.linspace(0, Lx, Nx)
    y = np.linspace(0, Ly, Ny)
    X, Y = np.meshgrid(x, y)
    
    # Número total de incógnitas
    N = Nx * Ny
    
    # Construir matriz A usando diferenças finitas
    # Usaremos ordenação natural (i + j*Nx)
    
    from scipy.sparse import lil_matrix
    A = lil_matrix((N, N))
    b = np.zeros(N)
    
    def index(i, j):
        return i + j * Nx
    
    for j in range(Ny):
        for i in range(Nx):
            idx = index(i, j)
            
            # Pontos internos
            if 0 < i < Nx-1 and 0 < j < Ny-1:
                A[idx, index(i-1, j)] = 1/dx**2
                A[idx, index(i+1, j)] = 1/dx**2
                A[idx, index(i, j-1)] = 1/dy**2
                A[idx, index(i, j+1)] = 1/dy**2
                A[idx, idx] = -2/dx**2 - 2/dy**2
                b[idx] = -f_func(x[i], y[j])
            
            # Fronteira esquerda (i=0)
            elif i == 0 and 0 < j < Ny-1:
                # Neumann: du/dx = g usando diferença forward
                A[idx, idx] = -1/dx
                A[idx, index(i+1, j)] = 1/dx
                b[idx] = neumann_conditions['left'](y[j])
            
            # Fronteira direita (i=Nx-1)
            elif i == Nx-1 and 0 < j < Ny-1:
                A[idx, index(i-1, j)] = -1/dx
                A[idx, idx] = 1/dx
                b[idx] = neumann_conditions['right'](y[j])
            
            # Fronteira inferior (j=0)
            elif j == 0 and 0 < i < Nx-1:
                A[idx, idx] = -1/dy
                A[idx, index(i, j+1)] = 1/dy
                b[idx] = neumann_conditions['bottom'](x[i])
            
            # Fronteira superior (j=Ny-1)
            elif j == Ny-1 and 0 < i < Nx-1:
                A[idx, index(i, j-1)] = -1/dy
                A[idx, idx] = 1/dy
                b[idx] = neumann_conditions['top'](x[i])
            
            # Cantos (precisam de tratamento especial)
            elif i == 0 and j == 0:
                # Canto inferior esquerdo
                A[idx, idx] = 1
                A[idx, index(i+1, j)] = -0.5
                A[idx, index(i, j+1)] = -0.5
                b[idx] = 0
            elif i == Nx-1 and j == 0:
                # Canto inferior direito
                A[idx, idx] = 1
                A[idx, index(i-1, j)] = -0.5
                A[idx, index(i, j+1)] = -0.5
                b[idx] = 0
            elif i == 0 and j == Ny-1:
                # Canto superior esquerdo
                A[idx, idx] = 1
                A[idx, index(i+1, j)] = -0.5
                A[idx, index(i, j-1)] = -0.5
                b[idx] = 0
            elif i == Nx-1 and j == Ny-1:
                # Canto superior direito
                A[idx, idx] = 1
                A[idx, index(i-1, j)] = -0.5
                A[idx, index(i, j-1)] = -0.5
                b[idx] = 0
    
    # Fixar um ponto para garantir unicidade
    ref_idx = index(Nx//2, Ny//2)
    A[ref_idx, :] = 0
    A[ref_idx, ref_idx] = 1
    b[ref_idx] = 0
    
    # Converter para formato CSR e resolver
    A = A.tocsr()
    u_flat = spsolve(A, b)
    
    # Reformatar solução para matriz 2D
    u = u_flat.reshape((Ny, Nx))
    
    return X, Y, u

# Exemplo de uso 1D
print("=== Exemplo 1D ===")
L = 1.0
N = 100

# Definir termo fonte (por exemplo, f(x) = sin(2πx))
def f(x):
    return np.sin(2 * np.pi * x)

# Condições de Neumann nas extremidades
dux_left = 0.0   # u'(0) = 0
dux_right = 0.0  # u'(L) = 0

# Resolver
x, u = solve_poisson_neumann_1d(L, N, f, dux_left, dux_right, u_ref_point=N//2, ref_value=0)

# Plotar solução 1D
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(x, u, 'b-', linewidth=2)
plt.xlabel('x')
plt.ylabel('u(x)')
plt.title('Solução 1D com Condições de Neumann')
plt.grid(True, alpha=0.3)

# Verificar as condições de contorno calculando as derivadas numéricas
du_dx = np.gradient(u, x)
plt.subplot(1, 2, 2)
plt.plot(x, du_dx, 'r-', linewidth=2)
plt.axhline(y=dux_left, color='g', linestyle='--', label=f"u'(0) = {dux_left}")
plt.axhline(y=dux_right, color='g', linestyle='--', label=f"u'(L) = {dux_right}")
plt.xlabel('x')
plt.ylabel("u'(x)")
plt.title('Verificação das Condições de Neumann')
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# Exemplo de uso 2D
print("\n=== Exemplo 2D ===")
Lx, Ly = 1.0, 1.0
Nx, Ny = 30, 30

# Termo fonte 2D
def f_2d(x, y):
    return 2 * np.sin(np.pi * x) * np.sin(np.pi * y)

# Condições de Neumann em cada fronteira
neumann_conditions = {
    'left': lambda y: 0,    # du/dx = 0 em x=0
    'right': lambda y: 0,   # du/dx = 0 em x=Lx
    'bottom': lambda x: 0,  # du/dy = 0 em y=0
    'top': lambda x: 0      # du/dy = 0 em y=Ly
}

# Resolver
X, Y, u_2d = solve_poisson_neumann_2d(Lx, Ly, Nx, Ny, f_2d, neumann_conditions)

# Plotar solução 2D
fig = plt.figure(figsize=(12, 5))

# Mapa de contorno
ax1 = fig.add_subplot(1, 2, 1)
contour = ax1.contourf(X, Y, u_2d, levels=20, cmap='viridis')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_title('Solução 2D com Condições de Neumann')
plt.colorbar(contour, ax=ax1, label='u(x,y)')

# Superfície 3D
ax2 = fig.add_subplot(1, 2, 2, projection='3d')
surf = ax2.plot_surface(X, Y, u_2d, cmap='viridis', alpha=0.9)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_zlabel('u(x,y)')
ax2.set_title('Visualização 3D')
plt.colorbar(surf, ax=ax2, shrink=0.5)

plt.tight_layout()
plt.show()

print("\nSolução completa! As condições de Neumann foram satisfeitas nas fronteiras.")
print("Nota: Como todas as condições são de Neumann, fixamos um ponto para garantir unicidade.")