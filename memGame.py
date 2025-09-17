import random
import math

CEP = .9  #close_enough_percentage


def closeEnough(correct, input, p):
  d = 0
  #correct = correct.split(); for c in correct, compare difference to input; get rid of white space in both correct and input
  if (len(correct) <= len(input)):
    for x in range(len(correct)):
      if correct[x] != input[x]:
        d += 1
    d += len(input) - len(correct)

  else:
    for x in range(len(input)):
      if correct[x] != input[x]:
        d += 1
    d += len(correct) - len(input)
  if (d <= math.ceil((len(correct) - (len(correct) * p)))):
    return True
  else:
    return False


thingsToRemember = [      #electron geometry, molecular geometry, bond angle
("2 bonds, 0 lone pairs", "linear, linear, 180"),
("3 bonds, 0 lone pairs", "trigonal planar, trigonal planar, 120"),
("2 bonds, 1 lone pairs", "trigonal planar, bent, <120"),
("4 bonds, 0 lone pairs", "tetrahedral, tetrahedral, 109.5"),
("3 bonds, 1 lone pairs", "tetrahedral, trigonal pyramidal, <109.5"),
("2 bonds, 2 lone pairs", "tetrahedral, bent, <109.5"),
("R-X","alkyl halide, X = Cl, Br, I"),
("C=C","alkene"),
("C triple bonded to C","alkyne"),
("R-OH","alcohol"),
("R-O-R","ether"),
("R-SH","thiol"),
("R-S-R","sulfide"),
("carbon ring","aromatic or arene"),
("R-(C=O)-R","ketone"),
("R-(C=O)-H","aldehyde"),
("R-(C=O)-OH","carboxylic acid"),
("R-(C=O)-X","acyl halide, X = Cl, Br, I"),
("R-(C=O)-O-(C=O)-R","anhydride"),
("R-(C=O)-O-R","ester"),
("R-(C=O)-(N-R)-R","amide"),
("R-(N-R)-R","amine"),
("Bronsted-Lowry acid","proton donor"),
("Lewis acid","electron pair acceptor"),
("Bronsted-Lowry base","proton acceptor"),
("Lewis base","electron pair donor"),

("electron charge ese", "4.8 x 10^-10 esu"),
#    ("percent ionic character", "(observed dipole / 100% ionic character dipole) * 100"),

'''("integral tanx", "ln|secx| + C"),
("integral secx", "ln|secx + tanx| + C"),
("integral sec(^2)x", "tanx + C"),
("integral cotx", "ln|sinx| + C"),
("integral cscx", "ln|cscx - cotx| + C"),
("derivative sec(^2)x", "tanx"),

("sin(a + b)", "sin(a)cos(b) + cos(a)sin(b)"),
("cos(a + b)", "cos(a)cos(b) - sin(a)sin(b)"),
("sin(2x)", "2sin(x)cos(x)"),
("cos(2x)", "cos^2(x) - sin^2(x)"),
("sin(^2)x", "1/2(1-cos(2x))"),
("cos(^2)x", "1/2(1+cos(2x))"),
("substitution for sqrt(a^2 - x^2)", "x = asin(theta)"),
("substitution for sqrt(a^2 + x^2)", "x = atan(theta)"),
("substitution for sqrt(x^2 - a^2)", "x = asec(theta)"),
("integral (1/sqrt(1-x^2))", "arcsinx + c"),
("integral (1/sqrt(1+x^2))", "arctanx + c"),'''
]

mode = input("mode (w or d): ")

completed = []
num = 0
right = False

while True:
  right = False
  i = random.choice(thingsToRemember)
  num += 1
  while i in completed:
    i = random.choice(thingsToRemember)

  if mode == 'r':
    m = random.randint(1, 2)

    while (right == False):
      if m == 1:
        answer = input(
            str(num) + "/" + str(len(thingsToRemember)) + ": " + i[0] + ": ")
        if closeEnough(i[1], answer, CEP):
          print("correct")
          right = True
        else:
          print("wrong, right: ", i[1])
          if answer == 's':
            right = True
      else:
        answer = input(
            str(num) + "/" + str(len(thingsToRemember)) + ": " + i[1] + ": ")
        if closeEnough(i[0], answer, CEP):
          print("correct")
          right = True
        else:
          print("wrong, right: ", i[0])
          if answer == 's':
            right = True
  elif mode == 'd':
    while (right == False):
      answer = input(
          str(num) + "/" + str(len(thingsToRemember)) + ": " + i[0] + ": ")
      if closeEnough(i[1], answer, CEP):
        print("correct")
        right = True

      else:
        print("wrong, right: ", i[1])
        if answer == 's':
          right = True
  elif mode == 'w':
    while (right == False):
      answer = input(
          str(num) + "/" + str(len(thingsToRemember)) + ": " + i[1] + ": ")
      if closeEnough(i[0], answer, CEP):
        print("correct")
        right = True
      else:
        print("wrong, right: ", i[0])
        if answer == 's':
          right = True
  completed.append(i)
  if len(completed) >= len(thingsToRemember):
    print("SET COMPLETED")
    completed = []
    num = 0




