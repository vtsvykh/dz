from scipy import stats

#ДИСКРЕТНАЯ ЧАСТЬ
Q = 100
P = 10
VC = 5
FC = 300
rD = 0.1
A = 1000
L = 1
tax = 0.2

Q1 = 80
Q2 = 100
Q3 = 120
p1 = 0.3
p2 = 0.3
p3 = 0.4

a = ((P - VC) / (A * (1 - 0.5 * L)) * (1 - tax))
b = (-FC - rD * (A * 0.5 * L))/ (A * (1 - 0.5 * L)) * (1 - tax)

ROE1 = a * Q1 + b
ROE2 = a * Q2 + b
ROE3 = a * Q3 + b

EROE = ROE1 * p1 + ROE2 * p2 + ROE3 * p3
sROE = ((EROE - ROE1)**2 * p1 + (EROE - ROE2)**2 * p2 + (EROE - ROE3)**2 * p3) ** 0.5

ROEmin = EROE - 3 * sROE
ROEmax = EROE + 3 * sROE

print('ROE1:', ROE1)
print('ROE2:', ROE2)
print('ROE3:', ROE3)

def u(ROE, p):
  sum = 0
  for i in range(len(ROE)):
    if ROE[i] > 0:
      sum += ROE[i] ** 0.5 * p[i]
    else:
      sum += -abs(ROE[i]) ** 0.5 * p[i]
  return sum

F = a * EROE - b * sROE**2

Eu = u([ROE1, ROE2, ROE3], [p1, p2, p3])
print('Eu:', Eu)

V = [p2 + p3, p1]
r = [1, 2]
R = V[0] * r[0] + V[1] * r[1]
print('R:', R)

print('\n' * 3)


#НЕПРЕРЫВНАЯ ЧАСТЬ
Eq = 100
sq = 10
Ey = a * Eq + b
sy = a * sq
print('Ey:', Ey)
print('sY:', sy)
yr = 0.1
z = (yr - Ey) / sy
print('z:', z)
P = 0.5 - 0.4599
Pp = stats.norm.cdf(z)
print('Pp:', Pp)

F = a * Ey - b * sy**2
print('F:', F)

y1 = Ey - 2 * sy
y2 = Ey
y3 = Ey + 2 * sy
Eu = u([y1, y2, y3], [0.16, 0.68, 0.16])
print('Eu:', Eu)

V = [1 - P, P]
r = [1, 2]
R = V[0] * r[0] + V[1] * r[1]
print('R:', R)

print()