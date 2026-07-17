import os, pickle
path = 'crop_model (2).pkl'
print('cwd:', os.getcwd())
print('exists:', os.path.exists(path))
try:
    with open(path, 'rb') as f:
        obj = pickle.load(f)
    print('type:', type(obj))
    try:
        print('repr:', repr(obj)[:400])
    except Exception as e:
        print('repr error:', type(e).__name__, e)
    if hasattr(obj, 'predict_proba'):
        print('has predict_proba')
    if hasattr(obj, 'predict'):
        print('has predict')
    if hasattr(obj, 'classes'):
        print('classes length:', len(obj.classes_))
    if hasattr(obj, 'steps'):
        print('pipeline steps:', [name for name, _ in obj.steps])
except Exception as e:
    print('error loading pickle:', type(e).__name__, e)
