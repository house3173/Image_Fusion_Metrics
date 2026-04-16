import numpy as np
from scipy.signal import convolve2d
from Qabf import get_Qabf
from Nabf import get_Nabf
from SSIM_Function import SSIM_fusion
from MS_SSIM_Function import MSSSIM_fusion
from MI_Function import MI_Fusion
from VIFF_Function import viff 

def EN_function(img):
    img = img.astype(np.uint8)

    hist = np.bincount(img.flatten(), minlength=256)
    prob = hist / np.sum(hist)

    prob = prob[prob > 0]  # tránh log(0)

    H = -np.sum(prob * np.log2(prob))
    return H


def SF_function(image):
    image_array = np.array(image)
    RF = np.diff(image_array, axis=0)
    RF1 = np.sqrt(np.mean(np.mean(RF ** 2)))
    CF = np.diff(image_array, axis=1)
    CF1 = np.sqrt(np.mean(np.mean(CF ** 2)))
    SF = np.sqrt(RF1 ** 2 + CF1 ** 2)
    SF = SF / 255.0
    return SF


def SD_function(image_array):
    m, n = image_array.shape
    u = np.mean(image_array)
    SD = np.sqrt(np.sum(np.sum((image_array - u) ** 2)) / (m * n))
    SD = SD / 255.0
    return SD

def MLI_function(image):
    mli = np.mean(image)
    mli = mli / 255.0
    return mli

def MSE_function(img1, img2, imgf):
    img1 = img1.astype(np.float64) / 255.0
    img2 = img2.astype(np.float64) / 255.0
    imgf = imgf.astype(np.float64) / 255.0

    mse_1f = np.mean((img1 - imgf) ** 2)
    mse_2f = np.mean((img2 - imgf) ** 2)

    mse = 0.5 * mse_1f + 0.5 * mse_2f

    return mse

def PSNR_function(img1, img2, imgf):
    img1 = img1.astype(np.float64)
    img2 = img2.astype(np.float64)
    imgf = imgf.astype(np.float64)
    
    mse_1f = np.mean((img1 - imgf) ** 2)
    psnr_1f = 10 * np.log10(255**2 / mse_1f)

    return psnr_1f


def fspecial_gaussian(shape, sigma):
    """
    2D gaussian mask - should give the same result as MATLAB's fspecial('gaussian',...)
    """
    m, n = [(ss - 1.) / 2. for ss in shape]
    y, x = np.ogrid[-m:m + 1, -n:n + 1]
    h = np.exp(-(x * x + y * y) / (2. * sigma * sigma))
    h[h < np.finfo(h.dtype).eps * h.max()] = 0
    sumh = h.sum()
    if sumh != 0:
        h /= sumh
    return h


def vifp_mscale(ref, dist):
    sigma_nsq = 2
    num = 0
    den = 0
    for scale in range(1, 5):
        N = 2 ** (4 - scale + 1) + 1
        win = fspecial_gaussian((N, N), N / 5)

        if scale > 1:
            ref = convolve2d(ref, win, mode='valid')
            dist = convolve2d(dist, win, mode='valid')
            ref = ref[::2, ::2]
            dist = dist[::2, ::2]

        mu1 = convolve2d(ref, win, mode='valid')
        mu2 = convolve2d(dist, win, mode='valid')
        mu1_sq = mu1 * mu1
        mu2_sq = mu2 * mu2
        mu1_mu2 = mu1 * mu2
        sigma1_sq = convolve2d(ref * ref, win, mode='valid') - mu1_sq
        sigma2_sq = convolve2d(dist * dist, win, mode='valid') - mu2_sq
        sigma12 = convolve2d(ref * dist, win, mode='valid') - mu1_mu2
        sigma1_sq[sigma1_sq < 0] = 0
        sigma2_sq[sigma2_sq < 0] = 0

        g = sigma12 / (sigma1_sq + 1e-10)
        sv_sq = sigma2_sq - g * sigma12

        g[sigma1_sq < 1e-10] = 0
        sv_sq[sigma1_sq < 1e-10] = sigma2_sq[sigma1_sq < 1e-10]
        sigma1_sq[sigma1_sq < 1e-10] = 0

        g[sigma2_sq < 1e-10] = 0
        sv_sq[sigma2_sq < 1e-10] = 0

        sv_sq[g < 0] = sigma2_sq[g < 0]
        g[g < 0] = 0
        sv_sq[sv_sq <= 1e-10] = 1e-10

        num += np.sum(np.log10(1 + g ** 2 * sigma1_sq / (sv_sq + sigma_nsq)))
        den += np.sum(np.log10(1 + sigma1_sq / sigma_nsq))
    vifp = num / den
    return vifp


def VIF_function(A, B, F):
    VIF = vifp_mscale(A, F) + vifp_mscale(B, F)
    return VIF

def VIFF_function(A, B, F):
    VIFF = viff(A, B, F)
    return VIFF


def CC_function(A, B, F):
    rAF = np.sum((A - np.mean(A)) * (F - np.mean(F))) / np.sqrt(
        np.sum((A - np.mean(A)) ** 2) * np.sum((F - np.mean(F)) ** 2))
    rBF = np.sum((B - np.mean(B)) * (F - np.mean(F))) / np.sqrt(
        np.sum((B - np.mean(B)) ** 2) * np.sum((F - np.mean(F)) ** 2))
    CC = np.mean([rAF, rBF])
    return CC


def corr2(a, b):
    a = a - np.mean(a)
    b = b - np.mean(b)
    r = np.sum(a * b) / np.sqrt(np.sum(a * a) * np.sum(b * b))
    return r


def SCD_function(A, B, F):
    r = corr2(F - B, A) + corr2(F - A, B)
    return r


def Qabf_function(A, B, F):
    return get_Qabf(A, B, F)


def Nabf_function(A, B, F):
    return Nabf_function(A, B, F)


def MI_function(A, B, F, gray_level=256):
    return MI_Fusion(A, B, F, gray_level)


def AG_function(image):
    image = image.astype(np.float32)

    dx = image[:, 1:] - image[:, :-1]
    dy = image[1:, :] - image[:-1, :]

    dx = dx[:-1, :]
    dy = dy[:, :-1]

    grad = np.sqrt(dx**2 + dy**2)

    ag = np.mean(grad)

    ag = ag / 255.0
    
    return ag


def SSIM_function(A, B, F):
    return SSIM_fusion(A, B, F)


def MS_SSIM_function(A, B, F):
    return MSSSIM_fusion(A, B, F)


def Nabf_function(A, B, F):
    Nabf = get_Nabf(A, B, F)
    return Nabf
