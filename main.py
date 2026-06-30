import fire  


def greet(name="World!", uppercase=False):
    msg = f"Hello, {name}"
    if uppercase:
            msg = msg.upper()
    return msg

class Maththools:
    def addition(self, a,b ):
        return int(a) + int(b)
    
    def subtract(self, a,b):
        return int(a) - int(b)
    
    def multiply(self, a,b):
        return int(a) * int(b)
    
    def divide(self, a,b):
        return int(a) / int(b)
    
    def modulo(self, a,b):
        return int(a) % int(b)
    




if __name__ == "__main__":
    fire.Fire({
        "math": Maththools(),
        "greet": greet        
    })


      