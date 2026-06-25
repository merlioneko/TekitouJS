import random

def unchicong():
     unchicong = list("ウンチコング")
     output = []
     while True:
          if len(unchicong) == 0:
               break
          value = random.choice(unchicong)
          output += value
          try:
               unchicong.remove(value)
          except:
               continue
          if len(output) == 1:
               unchicong += 'ー'
     return ' '.join(output)

def unchicong_dup():
     unchicong = list("ウンチーコグ")
     l = []
     for i in range(len("ウンチーコング")):
          l += random.choice(unchicong)
     return ' '.join(l)

if __name__ == '__main__':
    print(unchicong_dup())
          