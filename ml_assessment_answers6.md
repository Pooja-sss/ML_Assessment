# ML Assessment - Question 6

## Question

How would you approach LoRA for face consistency?

## Answer

I would use LoRA as a lightweight personalization layer on top of a base image model.

### Approach

1. Collect 10-20 clean face images with good angle and lighting variety.
2. Preprocess and moderate the images before training.
3. Train a LoRA adapter instead of a full model to reduce cost and training time.
4. Store the LoRA model id, owner id, and trigger token in the database.
5. During image generation, load the base model plus the user-specific LoRA adapter.
6. Save the generated outputs and metadata so the same face style can be reproduced later.

### Why LoRA

- cheaper than full fine-tuning
- faster to train
- easier to manage per user or brand
- good fit for face and branding consistency inside a SaaS platform
