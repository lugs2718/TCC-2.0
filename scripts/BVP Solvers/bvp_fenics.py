"""
Resolução de Problemas de Valor de Contorno com Condições de Neumann usando FEniCS

Instalação do FEniCS:
---------------------
# Opção 1: Usando conda (recomendado)
conda create -n fenics
conda activate fenics
conda install -c conda-forge fenics

# Opção 2: Usando Docker
docker run -ti -v $(pwd):/home/fenics/shared quay.io/fenicsproject/stable

# Opção 3: Usando apt (Ubuntu/Debian)
sudo apt-get install fenics
"""

from fenics import *
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Configurar para não exibir logs desnecessários
set_log_level(LogLevel.WARNING)

def solve_1d_neumann():
    """
    Resolve -u''(x) = f(x) em [0, 1]
    com u'(0) = g_L e u'(1) = g_R
    """
    print("=== Problema 1D com Condições de Neumann ===\n")
    
    # Criar malha 1D
    mesh = IntervalMesh(100, 0, 1)
    
    # Definir espaço de elementos finitos (P1 = polinômios lineares)
    V = FunctionSpace(mesh, 'P', 1)
    
    # Definir as condições de Neumann
    g_L = Constant(0.0)  # u'(0) = 0
    g_R = Constant(0.0)  # u'(1) = 0
    
    # Definir termo fonte
    f = Expression('sin(2*pi*x[0])', degree=2)
    
    # Definir a solução teste e trial
    u = TrialFunction(V)
    v = TestFunction(V)
    
    # Formulação variacional
    # ∫ ∇u·∇v dx = ∫ f·v dx + ∫_∂Ω g·v ds
    a = dot(grad(u), grad(v))*dx
    L = f*v*dx
    
    # Adicionar termos de Neumann nas fronteiras
    # Definir as fronteiras
    def boundary_left(x, on_boundary):
        return on_boundary and near(x[0], 0.0)
    
    def boundary_right(x, on_boundary):
        return on_boundary and near(x[0], 1.0)
    
    # Criar medidas para integração nas fronteiras
    boundary_markers = MeshFunction("size_t", mesh, mesh.topology().dim()-1, 0)
    
    class LeftBoundary(SubDomain):
        def inside(self, x, on_boundary):
            return boundary_left(x, on_boundary)
    
    class RightBoundary(SubDomain):
        def inside(self, x, on_boundary):
            return boundary_right(x, on_boundary)
    
    left = LeftBoundary()
    right = RightBoundary()
    
    left.mark(boundary_markers, 1)
    right.mark(boundary_markers, 2)
    
    # Redefinir medida ds para usar marcadores
    ds = Measure('ds', domain=mesh, subdomain_data=boundary_markers)
    
    # Adicionar condições de Neumann ao funcional linear
    L = f*v*dx + g_L*v*ds(1) + g_R*v*ds(2)
    
    # Como temos apenas condições de Neumann, precisamos fixar um ponto
    # para garantir unicidade. Vamos impor u(0.5) = 0
    
    # Criar uma condição de Dirichlet em um único ponto
    def midpoint(x, on_boundary):
        return near(x[0], 0.5)
    
    bc = DirichletBC(V, Constant(0.0), midpoint, method='pointwise')
    
    # Resolver o sistema
    u = Function(V)
    solve(a == L, u, bc)
    
    # Plotar solução
    plt.figure(figsize=(12, 5))
    
    # Extrair valores para plotagem
    x_vals = mesh.coordinates()[:, 0]
    u_vals = u.compute_vertex_values()
    
    # Ordenar por x (necessário para plotagem correta)
    idx = np.argsort(x_vals)
    x_vals = x_vals[idx]
    u_vals = u_vals[idx]
    
    plt.subplot(1, 2, 1)
    plt.plot(x_vals, u_vals, 'b-', linewidth=2, label='Solução u(x)')
    plt.xlabel('x')
    plt.ylabel('u(x)')
    plt.title('Solução 1D com Condições de Neumann (FEniCS)')
    plt.grid(True, alpha=0.3)
    plt.legend()
    
    # Calcular e plotar derivada
    V_grad = FunctionSpace(mesh, 'P', 1)
    u_grad = project(grad(u)[0], V_grad)
    grad_vals = u_grad.compute_vertex_values()[idx]
    
    plt.subplot(1, 2, 2)
    plt.plot(x_vals, grad_vals, 'r-', linewidth=2, label="u'(x)")
    plt.axhline(y=float(g_L), color='g', linestyle='--', label=f"u'(0) = {float(g_L)}")
    plt.axhline(y=float(g_R), color='g', linestyle='--', label=f"u'(1) = {float(g_R)}")
    plt.xlabel('x')
    plt.ylabel("u'(x)")
    plt.title('Verificação das Condições de Neumann')
    plt.grid(True, alpha=0.3)
    plt.legend()
    
    plt.tight_layout()
    plt.show()
    
    return u

def solve_2d_neumann():
    """
    Resolve -∆u = f em Ω = [0,1]×[0,1]
    com ∂u/∂n = g em toda a fronteira
    """
    print("\n=== Problema 2D com Condições de Neumann ===\n")
    
    # Criar malha 2D
    mesh = RectangleMesh(Point(0, 0), Point(1, 1), 30, 30)
    
    # Espaço de elementos finitos
    V = FunctionSpace(mesh, 'P', 1)
    
    # Termo fonte
    f = Expression('2*sin(pi*x[0])*sin(pi*x[1])', degree=2)
    
    # Condições de Neumann em cada parte da fronteira
    g_left = Constant(0.0)   # ∂u/∂n = 0 em x=0
    g_right = Constant(0.0)  # ∂u/∂n = 0 em x=1
    g_bottom = Constant(0.0) # ∂u/∂n = 0 em y=0
    g_top = Constant(0.0)    # ∂u/∂n = 0 em y=1
    
    # Marcar diferentes partes da fronteira
    boundary_markers = MeshFunction("size_t", mesh, mesh.topology().dim()-1, 0)
    
    class LeftBoundary(SubDomain):
        def inside(self, x, on_boundary):
            return on_boundary and near(x[0], 0.0)
    
    class RightBoundary(SubDomain):
        def inside(self, x, on_boundary):
            return on_boundary and near(x[0], 1.0)
    
    class BottomBoundary(SubDomain):
        def inside(self, x, on_boundary):
            return on_boundary and near(x[1], 0.0)
    
    class TopBoundary(SubDomain):
        def inside(self, x, on_boundary):
            return on_boundary and near(x[1], 1.0)
    
    # Marcar fronteiras
    LeftBoundary().mark(boundary_markers, 1)
    RightBoundary().mark(boundary_markers, 2)
    BottomBoundary().mark(boundary_markers, 3)
    TopBoundary().mark(boundary_markers, 4)
    
    # Definir medida de integração na fronteira
    ds = Measure('ds', domain=mesh, subdomain_data=boundary_markers)
    
    # Formulação variacional
    u = TrialFunction(V)
    v = TestFunction(V)
    
    a = dot(grad(u), grad(v))*dx
    L = f*v*dx + g_left*v*ds(1) + g_right*v*ds(2) + g_bottom*v*ds(3) + g_top*v*ds(4)
    
    # Fixar um ponto para unicidade (centro do domínio)
    def center(x, on_boundary):
        return near(x[0], 0.5) and near(x[1], 0.5)
    
    bc = DirichletBC(V, Constant(0.0), center, method='pointwise')
    
    # Resolver
    u = Function(V)
    solve(a == L, u, bc)
    
    # Plotar solução
    fig = plt.figure(figsize=(14, 6))
    
    # Extrair dados para plotagem
    x = mesh.coordinates()[:, 0]
    y = mesh.coordinates()[:, 1]
    u_vals = u.compute_vertex_values()
    
    # Criar grade regular para plotagem
    from scipy.interpolate import griddata
    xi = np.linspace(0, 1, 100)
    yi = np.linspace(0, 1, 100)
    Xi, Yi = np.meshgrid(xi, yi)
    Zi = griddata((x, y), u_vals, (Xi, Yi), method='cubic')
    
    # Contour plot
    ax1 = fig.add_subplot(1, 2, 1)
    contour = ax1.contourf(Xi, Yi, Zi, levels=20, cmap='viridis')
    ax1.set_xlabel('x')
    ax1.set_ylabel('y')
    ax1.set_title('Solução 2D com Condições de Neumann (FEniCS)')
    plt.colorbar(contour, ax=ax1, label='u(x,y)')
    
    # 3D surface plot
    ax2 = fig.add_subplot(1, 2, 2, projection='3d')
    surf = ax2.plot_surface(Xi, Yi, Zi, cmap='viridis', alpha=0.9)
    ax2.set_xlabel('x')
    ax2.set_ylabel('y')
    ax2.set_zlabel('u(x,y)')
    ax2.set_title('Visualização 3D')
    plt.colorbar(surf, ax=ax2, shrink=0.5)
    
    plt.tight_layout()
    plt.show()
    
    return u

def solve_mixed_boundary():
    """
    Exemplo com condições mistas: Dirichlet em parte da fronteira,
    Neumann no resto
    """
    print("\n=== Problema com Condições Mistas (Dirichlet + Neumann) ===\n")
    
    # Criar malha
    mesh = UnitSquareMesh(40, 40)
    V = FunctionSpace(mesh, 'P', 1)
    
    # Definir partes da fronteira
    def dirichlet_boundary(x, on_boundary):
        # Dirichlet em x=0 e x=1
        return on_boundary and (near(x[0], 0.0) or near(x[0], 1.0))
    
    # Condição de Dirichlet
    u_D = Expression('x[1]*(1-x[1])', degree=2)
    bc = DirichletBC(V, u_D, dirichlet_boundary)
    
    # Termo fonte
    f = Constant(1.0)
    
    # Condições de Neumann em y=0 e y=1
    g_bottom = Expression('0.5*x[0]*(1-x[0])', degree=2)  # Fluxo não-zero
    g_top = Expression('-0.5*x[0]*(1-x[0])', degree=2)    # Fluxo oposto
    
    # Marcar fronteiras para Neumann
    boundary_markers = MeshFunction("size_t", mesh, mesh.topology().dim()-1, 0)
    
    class BottomBoundary(SubDomain):
        def inside(self, x, on_boundary):
            return on_boundary and near(x[1], 0.0)
    
    class TopBoundary(SubDomain):
        def inside(self, x, on_boundary):
            return on_boundary and near(x[1], 1.0)
    
    BottomBoundary().mark(boundary_markers, 1)
    TopBoundary().mark(boundary_markers, 2)
    
    ds = Measure('ds', domain=mesh, subdomain_data=boundary_markers)
    
    # Formulação variacional
    u = TrialFunction(V)
    v = TestFunction(V)
    
    a = dot(grad(u), grad(v))*dx
    L = f*v*dx + g_bottom*v*ds(1) + g_top*v*ds(2)
    
    # Resolver
    u = Function(V)
    solve(a == L, u, bc)
    
    # Plotar
    plt.figure(figsize=(10, 8))
    
    # Preparar dados
    x = mesh.coordinates()[:, 0]
    y = mesh.coordinates()[:, 1]
    u_vals = u.compute_vertex_values()
    
    from scipy.interpolate import griddata
    xi = np.linspace(0, 1, 100)
    yi = np.linspace(0, 1, 100)
    Xi, Yi = np.meshgrid(xi, yi)
    Zi = griddata((x, y), u_vals, (Xi, Yi), method='cubic')
    
    # Plotar solução
    contour = plt.contourf(Xi, Yi, Zi, levels=20, cmap='coolwarm')
    plt.colorbar(contour, label='u(x,y)')
    
    # Adicionar setas indicando fluxo (gradiente)
    skip = 5
    U = np.gradient(Zi, axis=1)[::skip, ::skip]
    V = np.gradient(Zi, axis=0)[::skip, ::skip]
    plt.quiver(Xi[::skip, ::skip], Yi[::skip, ::skip], U, V, 
               alpha=0.5, color='black', scale=20)
    
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Problema Misto: Dirichlet (x=0,1) + Neumann (y=0,1)')
    
    # Adicionar anotações
    plt.text(0.5, -0.05, 'Neumann: ∂u/∂n = g_bottom', ha='center', transform=plt.gca().transAxes)
    plt.text(0.5, 1.02, 'Neumann: ∂u/∂n = g_top', ha='center', transform=plt.gca().transAxes)
    plt.text(-0.15, 0.5, 'Dirichlet', rotation=90, va='center', transform=plt.gca().transAxes)
    plt.text(1.05, 0.5, 'Dirichlet', rotation=90, va='center', transform=plt.gca().transAxes)
    
    plt.tight_layout()
    plt.show()
    
    return u

def solve_nonlinear_neumann():
    """
    Exemplo de problema não-linear com condições de Neumann
    -∇·(k(u)∇u) = f com k(u) = 1 + u²
    """
    print("\n=== Problema Não-Linear com Condições de Neumann ===\n")
    
    mesh = UnitSquareMesh(32, 32)
    V = FunctionSpace(mesh, 'P', 1)
    
    # Condição inicial
    u = Function(V)
    v = TestFunction(V)
    
    # Coeficiente não-linear
    def k(u):
        return 1 + u**2
    
    # Termo fonte
    f = Constant(1.0)
    
    # Condições de Neumann (zero em toda fronteira)
    g = Constant(0.0)
    
    # Formulação variacional não-linear
    F = k(u)*dot(grad(u), grad(v))*dx - f*v*dx - g*v*ds
    
    # Fixar um ponto para unicidade
    def center(x, on_boundary):
        return near(x[0], 0.5) and near(x[1], 0.5)
    
    bc = DirichletBC(V, Constant(0.0), center, method='pointwise')
    
    # Resolver problema não-linear
    solve(F == 0, u, bc)
    
    # Plotar
    plt.figure(figsize=(12, 5))
    
    # Preparar dados
    x = mesh.coordinates()[:, 0]
    y = mesh.coordinates()[:, 1]
    u_vals = u.compute_vertex_values()
    
    from scipy.interpolate import griddata
    xi = np.linspace(0, 1, 100)
    yi = np.linspace(0, 1, 100)
    Xi, Yi = np.meshgrid(xi, yi)
    Zi = griddata((x, y), u_vals, (Xi, Yi), method='cubic')
    
    # Contour plot
    plt.subplot(1, 2, 1)
    contour = plt.contourf(Xi, Yi, Zi, levels=20, cmap='plasma')
    plt.colorbar(contour, label='u(x,y)')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Solução do Problema Não-Linear')
    
    # Plot do coeficiente k(u)
    plt.subplot(1, 2, 2)
    k_vals = 1 + u_vals**2
    Ki = griddata((x, y), k_vals, (Xi, Yi), method='cubic')
    contour2 = plt.contourf(Xi, Yi, Ki, levels=20, cmap='viridis')
    plt.colorbar(contour2, label='k(u) = 1 + u²')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Coeficiente de Difusão k(u)')
    
    plt.tight_layout()
    plt.show()
    
    return u

# Executar exemplos
if __name__ == "__main__":
    print("=" * 60)
    print("EXEMPLOS DE PROBLEMAS COM CONDIÇÕES DE NEUMANN USANDO FENICS")
    print("=" * 60)
    
    # Exemplo 1D
    u_1d = solve_1d_neumann()
    
    # Exemplo 2D
    u_2d = solve_2d_neumann()
    
    # Exemplo com condições mistas
    u_mixed = solve_mixed_boundary()
    
    # Exemplo não-linear
    u_nonlinear = solve_nonlinear_neumann()
    
    print("\n" + "=" * 60)
    print("Todos os exemplos foram executados com sucesso!")
    print("=" * 60)