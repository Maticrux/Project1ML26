import numpy as np

def mean_squared_error_gd(y, tx, initial_w, max_iters, gamma):
    """Gradient descent algorithm.

    Args:
        y: numpy array of shape (N, )
        tx: numpy array of shape (N, D)
        initial_w: numpy array of shape (D, )
        max_iters: int, number of iterations
        gamma: float, step size

    Returns:
        w: numpy array of shape (D, ), final weights
        loss: float, final loss
    """
    w = initial_w
    for n_iter in range(max_iters):
        # compute the gradient and loss
        e = y - tx.dot(w)
        loss = 1/2 * np.mean(e**2)
        gradient = -tx.T.dot(e) / len(y)

        # update w by gradient
        w = w - gamma * gradient

    return w, loss

def mean_squared_error_sgd(y, tx, initial_w, max_iters, gamma, batchsize=1):
    """Stochastic gradient descent algorithm.

    Args:
        y: numpy array of shape (N, )
        tx: numpy array of shape (N, D)
        initial_w: numpy array of shape (D, )
        max_iters: int, number of iterations
        gamma: float, step size
        batchsize: int, size of the mini-batch

    Returns:
        w: numpy array of shape (D, ), final weights
        loss: float, final loss
    """
    w = initial_w
    for n_iter in range(max_iters):
        # select a random mini-batch
        indices = np.random.choice(len(y), batchsize, replace=False)
        y_batch = y[indices]
        tx_batch = tx[indices]

        # compute the gradient and loss
        e = y_batch - tx_batch.dot(w)
        loss = 1/2 * np.mean(e**2)
        gradient = -tx_batch.T.dot(e) / len(y_batch)

        # update w by gradient
        w = w - gamma * gradient

    return w, loss

def least_squares(y, tx ):
    """Least squares regression using normal equations."""
    # compute the weights using normal equations
    w = np.linalg.solve(tx.T.dot(tx), tx.T.dot(y))
    # compute the loss
    e = y - tx.dot(w)
    loss = 1/2 * np.mean(e**2)
    return w, loss

def ridge_regression(y, tx, lambdant ):
    """Ridge regression using normal equations"""
    # compute the weights using normal equations
    w = np.linalg.solve(tx.T.dot(tx) + 2 * lambdant * np.eye(tx.shape[1]), tx.T.dot(y))
    # compute the loss
    e = y - tx.dot(w)
    loss = 1/2 * np.mean(e**2) + lambdant * np.sum(w**2)
    return w, loss

def logistic_regression(y, tx, initial_w,max_iters, gamma):
    """Logistic regression using gradient descent"""
    w = initial_w
    for n_iter in range(max_iters):
        # compute the gradient and loss
        pred = 1 / (1 + np.exp(-tx.dot(w)))
        loss = -np.mean(y * np.log(pred) + (1 - y) * np.log(1 - pred))
        gradient = tx.T.dot(pred - y) / len(y)

        # update w by gradient
        w = w - gamma * gradient

    return w, loss

def reg_logistic_regression(y, tx, lambdant ,initial_w, max_iters, gamma):
    """Regularized logistic regression using gradient descent with regularization lambdant*weights^2"""
    w = initial_w
    for n_iter in range(max_iters):
        # compute the gradient and loss
        pred = 1 / (1 + np.exp(-tx.dot(w)))
        loss = -np.mean(y * np.log(pred) + (1 - y) * np.log(1 - pred)) + lambdant * np.sum(w**2)
        gradient = tx.T.dot(pred - y) / len(y) + 2 * lambdant * w

        # update w by gradient
        w = w - gamma * gradient

    return w, loss