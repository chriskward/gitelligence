import subprocess
from langchain_aws import ChatBedrock
from langchain_core.messages import HumanMessage, SystemMessage

def instruction(text, model_id) -> tuple[int,int]:
    
    total_tokens_in, total_tokens_out = 0, 0
    plan, commands = "", ""
    planning_complete, codegen_complete = False, False

    #    $aws configure - req. both keys
    chat = ChatBedrock(model_id=model_id)

    # generate plain english plan
    while not planning_complete:

        # not a tuple! replace triple quotes ''' '''maybe
        system_prompt = ("You are a helpful and logical assistant with knowledge of Git and The Linux Terminal.\n"
                         "Break the users request into a logical sequence of discrete steps for a Linux terminal in plain english not code.\n"
                         "If the user provides additional feedback, pay particular attention to this.\n"
                         "Output only a sequence of plain english steps, with each step on a new line and without any numbering, bullet points or explanation.")
        
        messages = [SystemMessage(content=system_prompt),
                    HumanMessage(content=f"Users Request: {text}")]
        
        reply = chat.invoke(messages)
        plan = reply.content
        total_tokens_in += reply.usage_metadata.get('input_tokens',0)       #llama model usage metadata?
        total_tokens_out += reply.usage_metadata.get('output_tokens',0)

        print(f"\n {plan} \n")

        while True:
            x = input("Proceed? (Y/N/Q): ").strip().upper()
            if x == "Q":
                return total_tokens_in, total_tokens_out
            elif x == "Y":
                planning_complete = True
                break
            elif x == "N":
                additional_prompt = input("Please provide clarification :")
                text = f"{text}. Users additional feedback: {additional_prompt}"
            else:
                print("Invalid Input")
        
        
    # generate BASH / GIT commands
    while not codegen_complete:

        # concat the strings not a tuple!
        system_prompt = ("You translate plain English stems into valid Ubuntu Linux Terminal and Git commands.\n"
                         "For each line of plain english text provided by the user, generate relevant BASH or GIT commands to action the line of text.\n"
                         "If the user provides additional feedback, pay particular attention to this.\n"
                         "Output only the raw commands and one valid command per line of output. Do not use any formatting, markdown or numbering and provide no explanation \n")
            
        messages = [SystemMessage(content = system_prompt),
                    HumanMessage(content=f"Plain English text provided by the user: {plan}")]
            
        reply = chat.invoke(messages)
        commands = reply.content
        total_tokens_in += reply.usage_metadata.get('input_tokens',0)
        total_tokens_out += reply.usage_metadata.get('output_tokens',0)

        print(f"\n {commands} \n")

        while True:
            x = input("Proceed? (Y/N/Q): ").strip().upper()
            if x == "Q":
                return total_tokens_in, total_tokens_out
            elif x == "Y":
                codegen_complete = True
                break
            elif x == "N":
                additional_prompt = input("Please provide clarification :")
                plan = f"{plan}. Users additional feedback: {additional_prompt}"
            else:
                print("Invalid Input")


    # A bit of string processing for subprocess() 
    list_commands = [line.strip() for line in commands.split("\n") if line.strip()]    # strip out occasional markdown - regex?
    joined_commands = " && ".join(list_commands)
        
    # Then Executing the generated commands with graceful failure   
    try:
        out = subprocess.run( joined_commands,
                              shell=True,
                              check=True,
                              text=True,
                              capture_output=True )
        if out.args:
            print(out.args)
        if out.stdout:
            print(out.stdout)
        if out.stderr:
            print(out.stderr)
        
    except subprocess.CalledProcessError as shell_error:
        print(shell_error)
        return total_tokens_in, total_tokens_out
        
    return total_tokens_in, total_tokens_out


