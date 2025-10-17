from _sbox_like import sbox_like_diffuse #acts on 4 bytes
from _t_function import t_function_diffuse #acts on 16 bytes
from random import randint as r

#setup
samples=1000000
'''
use mode='sbox' to test the sbox-like
use mode='tfunc' to test the t-function-like
'''
mode = 'sbox'
if mode=='sbox':
    f=sbox_like_diffuse
    input_size=4
else:
    f=t_function_diffuse
    input_size=16

#main
if __name__=='__main__':
    'COMMENT/UNCOMMENT/MODIFY AS NECESSARY'

    # 'demo input/output'
    # bytes_in = [0,0,0,0]
    # print(sbox_like_diffuse(bytes_in))

    # 'testing avg hamming distance w/ 1 bit input differential'
    # ham_dst_overall = []
    # for j in range(samples):
    #     ind_changed=r(0,input_size-1)

    #     a=[r(0,255) for i in range(input_size)]
    #     b=[v^(1<<r(0,7)) if i==ind_changed else v for i,v in enumerate(a)]

    #     a,b=f(a),f(b)

    #     ham_dst = [bin(a[i]^b[i]).count('1') for i in range(input_size)]
    #     ham_dst_overall.append(sum(ham_dst))
    # print('average bits flipped:', sum(ham_dst_overall)/len(ham_dst_overall))