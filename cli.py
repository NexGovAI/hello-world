import sys
from hello import saudacao

if __name__ == "__main__":
    alvo = sys.argv[1] if len(sys.argv) > 1 else "NexoGov"
    print(saudacao(alvo))
