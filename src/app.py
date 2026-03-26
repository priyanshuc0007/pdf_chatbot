from transformers import AutoModelForCausalLM, AutoTokenizer

 

# Choose one: "meta-llama/Llama-2-7b-chat-hf" or "meta-llama/Llama-2-13b-chat-hf"

model_name = "meta-llama/Llama-2-7b-chat-hf"  # or "meta-llama/Llama-2-13b-chat-hf"

 

# Download & load

tokenizer = AutoTokenizer.from_pretrained(model_name, use_auth_token=True)

model = AutoModelForCausalLM.from_pretrained(

    model_name,

    torch_dtype="auto",          # Use half precision automatically

    device_map="auto",           # Sends model to your GPU if available

    use_auth_token=True

)

 

# Quick test

prompt = "Extract the following fields from the text: Name, Date, Amount.\nText: 'On June 1st, John Smith paid $200 for services.'\nOutput as JSON."

inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

outputs = model.generate(**inputs, max_new_tokens=100)

print(tokenizer.decode(outputs[0], skip_special_tokens=True))