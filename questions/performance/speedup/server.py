import random

def generate(data):

    prompts = [
                {"template": "You run the same program on two computers, A and B.  On computer A, it takes {} seconds to run.  On computer B, it takes {} seconds.", "latency": True}, 
                {"template": "You are rendering a fractal image and you have two versions of the code, A and B.  Version A renders {},000 pixels/second, while version B renders {},000 pixels/second.", "latency": False},
                {"template": "You are considering two cable modem services from Comcast, A and B.  Service A provides a download speed of {} kB/sec, while service B provides {} kB/sec.", "latency": False},
                {"template": "Google has two configurations for its web servers, A and B.  Server configuration A is able to service {} requests/sec, while configuration B provides {} requests/sec.", "latency": False},
                {"template": "You try your favorite game with two different graphics cards, A and B.  On graphics card A your game runs at {} frames per second, while the game runs at {} frames per second on graphics card B.", "latency": False},
                {"template": "You are considering downloading a Linux distribution from two websites, A and B.  Website A estimates that the download will take {}0 minutes.  Website B estimates that the download will take {}0 minutes.", "latency": True}, 
                {"template": "You compile a program with two sets of compiler optimizations, A and B.  When you run the version compiled with optimization set A it takes {} minutes to run.  The version compiled with optimization set B takes {} minutes to run.", "latency": True}, 
                {"template": "You can communicate to a server using two different network routes, A and B.  When you ping the server using network route A, it takes {} ms, while network route B takes {} ms.", "latency": True}, 
		      ]

    speedupArelativeToB = bool(random.getrandbits(1))

    ### Rationale: ###
    #   Defaulting to b / a:
    #   - If A relative to B == true, we want to invert to a / b
    #   - If the prompt gives a latency, we invert i.e.: (1/b)/(1/a) == a / b
    #   If both are true the inversions cancel out. This is equivalent to a XOR operation.
    #   v2 instead inverted the numbers in the prompt but hopefully this is equivalent.
    ##################

    a = random.randint(5, 20)
    b = random.randint(5, 20)

    promptGroup = random.choice(prompts)
    

    #   XOR replaced by equivalent != for cleanliness.
    speedup = a / b if (speedupArelativeToB != promptGroup["latency"]) else b / a

    data["params"]["prompt"] = promptGroup["template"].format(a, b)
    data["params"]["relative"] = "A relative to B" if speedupArelativeToB else "B relative to A"
    data["correct_answers"]["ans_speedup"] = round(speedup, 3)

    #   Save parameters to decide on which feedback to give later
    data["params"]["latency"] = promptGroup["latency"]
    data["params"]["speedupArelativeToB"] = speedupArelativeToB

#   Does not modify scores field, only setups feedback.
def grade(data):
    
    #   Raw strings for pretty LaTeX equations
    if (data["params"]["speedupArelativeToB"] == True):
        data["feedback"]["explanation"] = r"Speedup of A relative to B is $\frac{\text{performance of A}}{\text{performance of B}}$"
    else:
        data["feedback"]["explanation"] = r"Speedup of B relative to A is $\frac{\text{performance of B}}{\text{performance of A}}$"

    #   Optional text should only appear if the question was given in terms of latencies.
    data["feedback"]["latency"] = r"Performance is $\frac{1}{\text{latency}}$" if data["params"]["latency"] == True else ""

