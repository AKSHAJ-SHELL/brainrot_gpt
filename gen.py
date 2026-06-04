import random

# Core vocab lists to maximize structural and character redundancy
users = ["[user_1]", "[user_2]", "[user_3]", "[alpha_rizzler]", "[sigma_grind]", "[ohio_npc]"]

phrases = [
    "bro has zero aura down bad in ohio.",
    "built different? nah he is cooked. absolutely cooked.",
    "lowkey tryna mew but the rizzler keeps yapping.",
    "he think he the alpha. he think he the main character.",
    "total skibidi behavior.",
    "chat is this real?",
    "bro got fanum taxed at the function.",
    "lost 500 aura points instantly. big L.",
    "no cap his mewing streak is insane.",
    "bro is locking in. double down on the grindset.",
    "sigma activities only.",
    "he really thought he had that unspoken rizz.",
    "it was just pure brainrot yapping.",
    "goated with the sauce? false. fraud detected.",
    "tracking his aura points like the stock market.",
    "down trending. critical levels of cringe.",
    "pack it up bro you are done.",
    "wallahi he is finished.",
    "gyatt in the chat for the fallen soldier.",
    "sending thoughts and prayers to his mewing streak.",
    "definition of a beta male.",
    "blud really tried to cook and burnt the whole kitchen down.",
    "skill issue honestly.",
    "context? he got negative aura after failing the vibe check.",
    "standard ohio NPC behavior. nothing new.",
    "the skibidi toilet grinding never stops.",
    "bro is living in a simulation. maximum copium achieved.",
    "let him cook. wait no do not let him cook.",
    "he is actively lowering the collective IQ of the group chat.",
    "look at his posture. zero mewing form.",
    "jawline absolutely cooked. bro needs to lock in immediately.",
    "certified rizzler? more like certified yapper.",
    "bro is yapping a whole lot of nothing.",
    "out here chasing clout.",
    "high key an L mans.",
    "fanum tax hit him hard. left him with zero aura and no pizza.",
    "tragic scenario.",
    "only in ohio do you see this level of brainrot.",
    "the matrix has him. he needs to wake up and start mewing.",
    "bro is an NPC. running the same dialogue tree every single day.",
    "screaming skibidi at the wall.",
    "nah because his aura is actually in the negatives now.",
    "how do you even recover from that? it is over for him.",
    "massive skill issue. bro lacks the core sigma mindset.",
    "too busy watching streams instead of locking in.",
    "chat is he cooked? look at the fit. zero drip. negative rizz.",
    "the final boss of ohio NPCs.",
    "bro is yapping into the void.",
    "nobody is listening to the alpha male podcast anymore.",
    "unspoken rizz is a myth.",
    "bro tried to rizz her up and got filed for emotional damage.",
    "the grindset is simple: wake up, mew, accumulate aura, avoid ohio.",
    "ignore the yappers. simple math.",
    "fried. baked. toasted. completely erased from the leaderboard.",
    "zero aura remaining.",
    "total skibidi energy coming from the chat today.",
    "we are reaching brainrot levels that should not even be possible.",
    "bro really thought he was the rizzler. the delusion is real.",
    "he needs a reality check and a new jawline.",
    "did he just try to fanum tax my lunch? that is a declaration of war.",
    "negative aura behavior.",
    "lock in chat. the stream is getting wild.",
    "bro is fighting for his life in the comment section.",
    "lost in the sauce. bro cannot even run a basic conversation.",
    "alpha behavior? nah that is pure NPC activity.",
    "bro is scripted. completely predictable.",
    "rip the mewing streak. he spoke out loud.",
    "the silent grind is broken. down to zero aura points.",
    "bro is cooking absolutely nothing. the stove is off.",
    "the kitchen is freezing. total fraud.",
    "skibidi lifestyle is exhausting. too much rizz to handle.",
    "need to step back and just mew in peace.",
    "chat is this the end of his arc?",
    "the main character just got humbled by a common NPC. wild times."
]

conjunctions = [" like ", " because ", " but ", " and ", " anyway ", "... ", " -> "]

def generate_brainrot_file(filename="input.txt", target_size_mb=1.2):
    target_bytes = target_size_mb * 1024 * 1024
    current_bytes = 0
    
    print(f"Generating high-density brainrot dataset...")
    
    with open(filename, "w", encoding="utf-8") as f:
        while current_bytes < target_bytes:
            # Construct structured dialogue line
            user = random.choice(users)
            
            # Combine 2 to 4 random brainrot phrases together to form long context blocks
            num_phrases = random.randint(2, 4)
            chosen_phrases = random.sample(phrases, num_phrases)
            
            # Stitch them together with random spacing/conjunctions
            body = ""
            for i, p in enumerate(chosen_phrases):
                if i > 0:
                    body += random.choice(conjunctions)
                body += p
            
            line = f"{user}: {body}\n"
            f.write(line)
            current_bytes += len(line.encode('utf-8'))
            
    print(f"Success! '{filename}' created successfully.")
    print(f"Final File Size: {current_bytes / (1024*1024):.2f} MB")

if __name__ == "__main__":
    generate_brainrot_file()