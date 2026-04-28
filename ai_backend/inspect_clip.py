from transformers import CLIPProcessor, CLIPModel
import torch
p=CLIPProcessor.from_pretrained('openai/clip-vit-base-patch32')
m=CLIPModel.from_pretrained('openai/clip-vit-base-patch32')
inputs=p(text=['hello'], return_tensors='pt', padding=True)
out=m.get_text_features(**inputs)
print(type(out))
print([k for k in dir(out) if not k.startswith('_')])
print('is tensor?', isinstance(out, torch.Tensor))
print('has pooler_output:', hasattr(out,'pooler_output'))
print('has text_embeds:', hasattr(out,'text_embeds'))
print('pooler_output shape:', getattr(out,'pooler_output',None).shape if hasattr(out,'pooler_output') else None)
print('done')
