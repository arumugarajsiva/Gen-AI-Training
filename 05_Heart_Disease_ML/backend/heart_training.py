import os
from matplotlib import pyplot as plt
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix
import seaborn as sns
import joblib

#Create a new folder for the model if it doesn't exist
if not os.path.exists("models"):
    os.makedirs('models')

#Create data frame for our training data
df = pd.read_csv('./hd_training_dataset.csv')

#Display basic information about the dataset
print('Dataset Information:')
print(df.info())
print(f"\nHeart Cases: {df['heart_disease'].sum()}")

#Split the dataset into features and target variable
feature_columns = ['age', 'weight', 'bloodSugar', 'bloodPressure', 'smoker', 'chronic_disease', 'diabetic', 'alcoholic']
X = df[feature_columns].values
Y = df['heart_disease'].values

#Split the dataset into training and testing sets
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=42, stratify=Y)

#Print the shape of the training and testing sets
print(f"\nTraining Set Shape: {X_train.shape}, {Y_train.shape}")
print(f"Testing Set Shape: {X_test.shape}, {Y_test.shape}")

#Train model
model = LogisticRegression(max_iter=1000, random_state=42)
model.fit(X_train, Y_train)

#Make predictions on the test set
y_predictions = model.predict(X_test)
y_pred_proba = model.predict_proba(X_test)[:, 1]

#Calculate other matrics
accuracy = accuracy_score(Y_test, y_predictions)
precision = precision_score(Y_test, y_predictions)
sensitivity = recall_score(Y_test, y_predictions)
cm = confusion_matrix(Y_test, y_predictions)
tn, fp, fn, tp = cm.ravel()
specificity_score = tn / (tn + fp)
roc_auc = roc_auc_score(Y_test, y_pred_proba)

#Print the evaluation metrics
print(f"\nAccuracy: {accuracy}")
print(f"Precision: {precision}")
print(f"Sensitivity (Recall): {sensitivity}")
print(f"Specificity: {specificity_score}")
print(f"ROC AUC Score: {roc_auc}")

#Create and save confusion matrix
plt.figure(figsize=(6, 4))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['No Heart Disease', 'Heart Disease'], yticklabels=['No Heart Disease', 'Heart Disease'])
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.savefig('models/confusion_matrix.png')
plt.show()

#Create and save ROC curve
from sklearn.metrics import roc_curve
fpr, tpr, thresholds = roc_curve(Y_test, y_pred_proba)
plt.figure(figsize=(6, 4))
plt.plot(fpr, tpr, color='blue', label=f'ROC Curve (AUC = {roc_auc:.2f})')
plt.plot([0, 1], [0, 1], color='red', linestyle='--')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('Receiver Operating Characteristic (ROC) Curve')
plt.legend(loc='lower right')
plt.savefig('models/roc_curve.png')
plt.show()

#Feature importance 
feature_importance = pd.DataFrame({'Feature': feature_columns, 'Importance': model.coef_[0]}).sort_values(by='Importance', ascending=False)
plt.figure(figsize=(10,6))
sns.barplot(x='Importance', y='Feature', data=feature_importance)
plt.title('Feature Importance')
plt.savefig('models/feature_importance.png')
plt.show()

#Save all results in a text file
with open('models/model_results.txt', 'w') as f:
    f.write(f"Accuracy: {accuracy}\n")
    f.write(f"Precision: {precision}\n")
    f.write(f"Sensitivity (Recall): {sensitivity}\n")
    f.write(f"Specificity: {specificity_score}\n")
    f.write(f"ROC AUC Score: {roc_auc}\n")
    f.write(f"Confusion Matrix:\n{cm}\n")
    f.write(str(cm))
    f.write("\nFeature Importance")
    f.write(feature_importance.to_string(index=False))

#Save the trained model
joblib.dump(model, 'models/heart_disease_model.pkl')
print("\nTrained model saved to models/heart_disease_model.pkl")

#Save Features for later use
pd.Series(feature_columns).to_csv('models/features.csv', index=False, header=['feature'])

print(f"\nModel Saved to models/heart_disease_model.pkl")
print("Training completed and results saved")
print(f"\nTarget Accuracy: {accuracy:.2f} - Model Saved successfully in models directory")