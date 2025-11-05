import numpy as np

###
"""
    PCA: Principal Component Analysis

    Finds set dimensional set such that all dimensions are 
    orthogonal and ranked according to data variance

    Found transformation should:
    - have features that are linearly independent features
    - have Reduced dimensionality
    - have minimized projection error
    - have Maximum variance
"""
###



def pca(data: np.ndarray, 
        n_components: int, 
        standardize: bool = True,
        ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Performace dimensionality reduction via Principal Component Analysis"""
    if standardize:
        stds = data.std(axis=0)
        stds[stds == 0] = 1.0   # prevent division by zero
        data = (data - data.mean(axis=0)) / stds
    
    cov = np.cov(data.T)

    # Eigen Decomposition Method (Instead of SVD Single Value Decomposition)
    # From David Oniani on YouTube

    eigval, eigvec = np.linalg.eig(cov)

    idx = np.argsort(eigval)[::-1][:n_components]
    eigval, eigvec = eigval[idx], eigvec[:, idx]

    feat = data @ eigvec

    return feat, eigval, eigvec



    
