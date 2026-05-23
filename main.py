import sys
import os 

print(os.path.expanduser("~"))
print("Fired on import!")
def main():
    print("Hello from phytonlearn!")
    print("file " + sys.argv[0] + " with arguments: " + " ".join(sys.argv[1:]))
    print("Fired only on call!")

if __name__ == "__main__":
    main()
