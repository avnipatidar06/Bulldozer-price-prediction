from predict import model, feature_names, model_info

print("✅ Model loaded successfully!")
print(f"Model: {model_info['model_name']}")
print(f"Training Score: {model_info['train_score']:.4f}")
print(f"Number of Features: {len(feature_names)}")

print("\nFirst 10 Features:")
for feature in feature_names[:10]:
    print("-", feature)