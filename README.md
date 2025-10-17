# nonlinear diffusion layers
this project is for the 2025-6 competitive research club

## literature review
analyzing existing literature on nonlinear diffusion layers in block cipher design \
galois library ([github](https://github.com/mhostetter/galois)) **MUST** be installed for _sbox_like.py to work\
\
these implementations are all proofs of concept
* implementation **IS** vulnerable to side-channel attacks
* values in implementation have more secure alternatives
* implementation of some parts may be slow to run

### file overview
* _sbox_like.py: uses an s-box like approach to the topic
  * maps 32 bits to 32 bits using modified nyberg s-box
  * uses galois library ([github](https://github.com/mhostetter/galois)) for inversion on galois field
    * library takes some time to initialize, ~5s to get GF() object on my machine
  * main function: sbox_like_diffuse, maps 4 bytes => 4 bytes
    * in implementatino, 4 bytes represented with list of 4 ints between 0 and 255

* _t_function.py: uses a modified t-function as diffusion function
  * maps 128 bits to 128 bits using modified t-function
    * see paper/code for more detail on how it works
  * main function: t_function_diffuse, maps 16 bytes => 16 bytes
    * in implementation, 16 bytes represented with list of 16 ints between 0 and 255
   
* main.py: input/output and testing for the two implementations
  * allows sample input/output
  * allows testing if strict avalanche criterion met
    * default 10<sup>6</sup> samples is for thoroughness, may take a bit to run
