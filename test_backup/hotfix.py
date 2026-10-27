import struct

def ror8(val, n):
    n = n % 8
    return ((val >> n) | (val << (8 - n))) & 0xFF

def sub_18064D630(sbox, key, seed):
    seed = bytearray(seed)
    a5 = 16
    
    for v9 in range(256):
        op = sbox[v9]
        
        # === LABEL_265 类型: XOR/ADD/SUB/NOT 单字节操作 ===
        if op == 0x00:
            seed[0xFFA1EAF % a5] ^= key[182] ^ 0xA1
        elif op == 0x02:
            seed[0x5ADBAA1 % a5] ^= key[224] ^ 0x23
        elif op == 0x03:
            seed[0x449332E0 % a5] ^= key[35] ^ 0x5A
        elif op == 0x04:
            seed[0xE4908623 % a5] ^= key[90] ^ 0xB5
        elif op == 0x06:
            seed[0x32E7DB5 % a5] = (seed[0x32E7DB5 % a5] - key[164] + 41) & 0xFF
        elif op == 0x08:
            seed[0x590781D7 % a5] ^= key[62] ^ 0x09
        elif op == 0x0A:
            seed[0xACE7709 % a5] ^= key[168] ^ 0xCB
        elif op == 0x0E:
            idx = 0x51029A9D % a5
            seed[idx] = key[236] ^ (~seed[idx] & 0xFF)
        elif op == 0x0F:
            seed[0x8E0782EC % a5] = (seed[0x8E0782EC % a5] - key[255] + 58) & 0xFF
        elif op == 0x11:
            seed[0xD5EB08C6 % a5] ^= key[113] ^ 0x70
        elif op == 0x14:
            seed[0xE15E7673 % a5] ^= key[106] ^ 0x85
        elif op == 0x15:
            seed[0xD6DAC76A % a5] ^= key[133] ^ 0x34
        elif op == 0x19:
            seed[0x87A5594E % a5] ^= key[217] ^ 0x38
        elif op == 0x1F:
            seed[0xDE54B47C % a5] ^= key[79] ^ 0xD6
        elif op == 0x20:
            seed[0x28D714F % a5] = (seed[0x28D714F % a5] - key[214] - 65) & 0xFF
        elif op == 0x21:
            seed[0xDE8446D6 % a5] ^= key[65]
        elif op == 0x22:
            seed[0x5BECA241 % a5] ^= key[0] ^ 0xC3
        elif op == 0x25:
            seed[0x14AC6A7A % a5] = (seed[0x14AC6A7A % a5] - key[85] + 60) & 0xFF
        elif op == 0x27:
            seed[0x3D90DCC4 % a5] ^= key[119] ^ 0x5E
        elif op == 0x29:
            seed[0xD6DEF15E % a5] = (seed[0xD6DEF15E % a5] - key[169] + 56) & 0xFF
        elif op == 0x2A:
            seed[0x87C0C2A9 % a5] = (seed[0x87C0C2A9 % a5] - key[200] - 107) & 0xFF
        elif op == 0x2B:
            seed[0xE4943AC8 % a5] = (seed[0xE4943AC8 % a5] - key[107] + 126) & 0xFF
        elif op == 0x2C:
            seed[0x625F0E6B % a5] ^= key[130] ^ 0x3D
        elif op == 0x2F:
            seed[0xE4023A0C % a5] = (seed[0xE4023A0C % a5] - key[159] + 26) & 0xFF
        elif op == 0x30:
            seed[0x99AF209F % a5] = (seed[0x99AF209F % a5] - key[230] - 17) & 0xFF
        elif op == 0x31:
            seed[0x19A078E6 % a5] ^= key[17] ^ 0x90
        elif op == 0x33:
            seed[0xE513E90 % a5] ^= key[19] ^ 0x8A
        elif op == 0x35:
            seed[0x462D418A % a5] = (seed[0x462D418A % a5] - key[37] - 84) & 0xFF
        elif op == 0x36:
            seed[0xF7A58225 % a5] ^= key[84] ^ 0xC7
        elif op == 0x3A:
            seed[0xB169DE79 % a5] = (seed[0xB169DE79 % a5] - key[88] + 69) & 0xFF
        elif op == 0x3B:
            seed[0xA66C2758 % a5] = (seed[0xA66C2758 % a5] - key[187] + 110) & 0xFF
        elif op == 0x3C:
            seed[0x3D5D88BB % a5] ^= key[146] ^ 0x0D
        elif op == 0x3D:
            seed[0xBA90B092 % a5] = (seed[0xBA90B092 % a5] - key[13] + 100) & 0xFF
        elif op == 0x40:
            seed[0x501CD3EF % a5] = (seed[0x501CD3EF % a5] - key[246] + 31) & 0xFF
        elif op == 0x46:
            seed[0x3BCAA0F5 % a5] = (seed[0x3BCAA0F5 % a5] - key[228] - 23) & 0xFF
        elif op == 0x48:
            seed[0xB7D6BF17 % a5] = (seed[0xB7D6BF17 % a5] - key[126] - 73) & 0xFF
        elif op == 0x4A:
            seed[0x1BF99E49 % a5] = (seed[0x1BF99E49 % a5] - key[232] - 11) & 0xFF
        elif op == 0x4D:
            seed[0x1CDF35A2 % a5] = (seed[0x1CDF35A2 % a5] - key[221] - 44) & 0xFF
        elif op == 0x4F:
            seed[0x8D42412C % a5] = (seed[0x8D42412C % a5] - key[63] - 6) & 0xFF
        elif op == 0x51:
            seed[0x3345B906 % a5] = (seed[0x3345B906 % a5] - key[177] + 80) & 0xFF
        elif op == 0x53:
            seed[0x56AD7FB0 % a5] = (seed[0x56AD7FB0 % a5] - key[179] + 86) & 0xFF
        elif op == 0x54:
            seed[0x9118DFB3 % a5] = (seed[0x9118DFB3 % a5] - key[170] + 59) & 0xFF
        elif op == 0x56:
            seed[0xB21C23C5 % a5] = (seed[0xB21C23C5 % a5] - key[116] - 103) & 0xFF
        elif op == 0x57:
            seed[0xCEA18774 % a5] ^= key[103] ^ 0x8E
        elif op == 0x5C:
            seed[0x291AC95B % a5] ^= key[178] ^ 0xAD
        elif op == 0x5F:
            seed[0xEDD6C2BC % a5] = (seed[0xEDD6C2BC % a5] - key[143] - 22) & 0xFF
        elif op == 0x62:
            seed[0x75A82181 % a5] ^= key[64] ^ 0x03
        elif op == 0x66:
            seed[0x8AAF0A95 % a5] = (seed[0x8AAF0A95 % a5] - key[4] + 73) & 0xFF
        elif op == 0x67:
            seed[0xFEA81304 % a5] = (seed[0xFEA81304 % a5] - key[183] + 98) & 0xFF
        elif op == 0x69:
            seed[0xB5B9D99E % a5] ^= key[233] ^ 0x08
        elif op == 0x6B:
            seed[0x87A06508 % a5] = (seed[0x87A06508 % a5] - key[171] + 62) & 0xFF
        elif op == 0x6E:
            seed[0x2CA9137D % a5] = (seed[0x2CA9137D % a5] - key[76] + 33) & 0xFF
        elif op == 0x6F:
            seed[0x9DCF984C % a5] = (seed[0x9DCF984C % a5] - key[223] - 38) & 0xFF
        elif op == 0x73:
            seed[0x278010D0 % a5] = (seed[0x278010D0 % a5] - key[83] + 54) & 0xFF
        elif op == 0x75:
            seed[0x653CA5CA % a5] = (seed[0x653CA5CA % a5] - key[101] + 108) & 0xFF
        elif op == 0x79:
            seed[0x8BBAB5AE % a5] = (seed[0x8BBAB5AE % a5] - key[185] + 104) & 0xFF
        elif op == 0x7B:
            seed[0x96CEA198 % a5] ^= key[251] ^ 0xD2
        elif op == 0x7E:
            seed[0xA5B1704D % a5] ^= key[220] ^ 0x2F
        elif op == 0x7F:
            seed[0x81CDC1DC % a5] = (seed[0x81CDC1DC % a5] - key[47] - 54) & 0xFF
        elif op == 0x80:
            seed[0x67CFC92F % a5] = (seed[0x67CFC92F % a5] - key[54] - 33) & 0xFF
        elif op == 0x83:
            seed[0x6E583760 % a5] ^= key[163] ^ 0xDA
        elif op == 0x88:
            seed[0xE69E3C57 % a5] = (seed[0xE69E3C57 % a5] - key[190] + 119) & 0xFF
        elif op == 0x89:
            seed[0x95805BE % a5] ^= key[137] ^ 0x28
        elif op == 0x8A:
            seed[0x56DF0589 % a5] ^= key[40] ^ 0x4B
        elif op == 0x8C:
            seed[0xAA1A684B % a5] = (seed[0xAA1A684B % a5] - key[226] - 29) & 0xFF
        elif op == 0x8D:
            seed[0x3E6C51E2 % a5] = (seed[0x3E6C51E2 % a5] - key[29] - 108) & 0xFF
        elif op == 0x8E:
            seed[0x47B11D % a5] ^= key[108] ^ 0x7F
        elif op == 0x92:
            seed[0xFC703AF1 % a5] ^= key[240] ^ 0xF3
        elif op == 0x95:
            seed[0x7E898FEA % a5] ^= key[5] ^ 0xB4
        elif op == 0x96:
            seed[0xBE821705 % a5] ^= key[180] ^ 0xA7
        elif op == 0x97:
            seed[0x97CCADB4 % a5] ^= key[167] ^ 0xCE
        elif op == 0x9B:
            seed[0x71DC56B8 % a5] = (seed[0x71DC56B8 % a5] - key[155] + 14) & 0xFF
        elif op == 0x9C:
            seed[0x35C27A9B % a5] ^= key[242] ^ 0xED
        elif op == 0x9F:
            seed[0x249E10FC % a5] = (seed[0x249E10FC % a5] - key[207] - 86) & 0xFF
        elif op == 0xA2:
            seed[0x5215E0C1 % a5] = (seed[0x5215E0C1 % a5] - key[128] - 67) & 0xFF
        elif op == 0xA3:
            seed[0x7BDB4080 % a5] = (seed[0x7BDB4080 % a5] - key[67] + 6) & 0xFF
        elif op == 0xA4:
            seed[0x8B36DD43 % a5] ^= key[250] ^ 0xD5
        elif op == 0xA6:
            seed[0x55EC8DD5 % a5] = (seed[0x55EC8DD5 % a5] - key[68] + 9) & 0xFF
        elif op == 0xA8:
            seed[0x77C312F7 % a5] ^= key[222] ^ 0x29
        elif op == 0xA9:
            seed[0xA2CC01DE % a5] ^= key[41] ^ 0x48
        elif op == 0xAE:
            seed[0x4631DEBD % a5] ^= key[140] ^ 0x1F
        elif op == 0xB0:
            seed[0xDF712B1F % a5] ^= key[102] ^ 0x91
        elif op == 0xB2:
            seed[0xDC2AAA91 % a5] ^= key[16] ^ 0x93
        elif op == 0xB5:
            seed[0x460F4A0A % a5] = (seed[0x460F4A0A % a5] - key[165] + 44) & 0xFF
        elif op == 0xB6:
            seed[0x1BC168A5 % a5] = (seed[0x1BC168A5 % a5] - key[212] - 71) & 0xFF
        elif op == 0xB9:
            seed[0x5D74ADEE % a5] ^= key[249] ^ 0xD8
        elif op == 0xBB:
            seed[0x22325BD8 % a5] ^= key[59] ^ 0x12
        elif op == 0xBD:
            seed[0xC7DC8912 % a5] = (seed[0xC7DC8912 % a5] - key[141] - 28) & 0xFF
        elif op == 0xBE:
            seed[0xD82FCB8D % a5] = (seed[0xD82FCB8D % a5] - key[28] - 111) & 0xFF
        elif op == 0xC4:
            seed[0xCCDB51E3 % a5] = (seed[0xCCDB51E3 % a5] - key[26] - 117) & 0xFF
        elif op == 0xC6:
            seed[0xE195A775 % a5] = (seed[0xE195A775 % a5] - key[100] + 105) & 0xFF
        elif op == 0xCB:
            seed[0xB62AFC68 % a5] = (seed[0xB62AFC68 % a5] - key[139] - 34) & 0xFF
        elif op == 0xCC:
            seed[0x3DE9498B % a5] ^= key[34] ^ 0x5D
        elif op == 0xCD:
            seed[0x1A94AE22 % a5] ^= key[93] ^ 0xAC
        elif op == 0xCE:
            seed[0x390F9C5D % a5] = (seed[0x390F9C5D % a5] - key[172] + 65) & 0xFF
        elif op == 0xD0:
            seed[0xC7C5D5BF % a5] = (seed[0xC7C5D5BF % a5] - key[134] - 49) & 0xFF
        elif op == 0xD2:
            seed[0x1F5AA31 % a5] ^= key[48] ^ 0x33
        elif op == 0xD4:
            seed[0xDE2A7233 % a5] ^= key[42] ^ 0x45
        elif op == 0xD7:
            seed[0xA6F513F4 % a5] ^= key[231] ^ 0x0E
        elif op == 0xD8:
            seed[0x607032E7 % a5] ^= key[14] ^ 0x99
        elif op == 0xDC:
            seed[0xBC066BDB % a5] = (seed[0xBC066BDB % a5] - key[50] - 45) & 0xFF
        elif op == 0xDE:
            seed[0x14C6512D % a5] ^= key[60] ^ 0x0F
        elif op == 0xDF:
            seed[0x62EA9F3C % a5] ^= key[15] ^ 0x96
        elif op == 0xE1:
            seed[0x44278796 % a5] = (seed[0x44278796 % a5] - key[1] + 64) & 0xFF
        elif op == 0xE2:
            seed[0x4A75E001 % a5] = (seed[0x4A75E001 % a5] - key[192] + 125) & 0xFF
        elif op == 0xE4:
            seed[0xC948D683 % a5] = (seed[0xC948D683 % a5] - key[58] - 21) & 0xFF
        elif op == 0xE5:
            seed[0x80CFE73A % a5] = (seed[0x80CFE73A % a5] - key[21] + 124) & 0xFF
        elif op == 0xEA:
            seed[0x75B05869 % a5] = (seed[0x75B05869 % a5] - key[136] - 43) & 0xFF
        elif op == 0xEB:
            seed[0x7FCC7988 % a5] = (seed[0x7FCC7988 % a5] - key[43] - 66) & 0xFF
        elif op == 0xEC:
            seed[0x3DA1522B % a5] = (seed[0x3DA1522B % a5] - key[66] + 3) & 0xFF
        elif op == 0xEF:
            seed[0xD5AA14CC % a5] ^= key[95] ^ 0xA6
        elif op == 0xF0:
            seed[0xEB12905F % a5] ^= key[166] ^ 0xD1
        elif op == 0xF3:
            seed[0x9E097550 % a5] ^= key[211] ^ 0x4A
        elif op == 0xF6:
            seed[0xFEA0BBE5 % a5] = (seed[0xFEA0BBE5 % a5] - key[20] + 121) & 0xFF
        elif op == 0xF7:
            seed[0xE9DC3F14 % a5] ^= key[135] ^ 0x2E
        elif op == 0xF8:
            seed[0x808F3187 % a5] ^= key[46] ^ 0x39
        elif op == 0xF9:
            seed[0x1C35E62E % a5] = (seed[0x1C35E62E % a5] - key[57] - 24) & 0xFF
        elif op == 0xFA:
            seed[0xAF332439 % a5] ^= key[24] ^ 0x7B
            
        # === LABEL_13 类型: 交换 (v17, v18) ===
        elif op == 0x07:
            v17 = 0xC91E39A4 % a5; v18 = (key[215] + 2031236414) % a5
            seed[v17], seed[v18] = seed[v18], seed[v17]
        elif op == 0x09:
            v17 = 0x7912353E % a5; v18 = (key[9] + 477404584) % a5
            seed[v17], seed[v18] = seed[v18], seed[v17]
        elif op == 0x12:
            v17 = 0x70C1C71 % a5; v18 = (key[112] - 513902989) % a5
            seed[v17], seed[v18] = seed[v18], seed[v17]
        elif op == 0x16:
            v17 = 0xEECC7085 % a5; v18 = (key[52] + 553224999) % a5
            seed[v17], seed[v18] = seed[v18], seed[v17]
        elif op == 0x17:
            v17 = 0xD333A134 % a5; v18 = (key[39] - 2019206834) % a5
            seed[v17], seed[v18] = seed[v18], seed[v17]
        elif op == 0x18:
            v17 = 0x20F98B27 % a5; v18 = (key[78] + 1624853209) % a5
            seed[v17], seed[v18] = seed[v18], seed[v17]
        elif op == 0x1B:
            v17 = 0x76076238 % a5; v18 = (key[27] - 344931726) % a5
            seed[v17], seed[v18] = seed[v18], seed[v17]
            
        # === LABEL_69 类型: 交换 (v22, v23) ===
        elif op == 0x3E:
            v22 = 0x5111550D % a5; v23 = (key[156] + 1344066543) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x3F:
            v22 = 0xA6B1139C % a5; v23 = (key[239] + 870883062) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x43:
            v22 = 0x52111520 % a5; v23 = (key[99] - 589935462) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x44:
            v22 = 0xD2EFDF63 % a5; v23 = (key[154] + 1003135221) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x45:
            v22 = 0xDCD64C9A % a5; v23 = (key[245] + 40292324) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x4B:
            v22 = 0xD52027E8 % a5; v23 = (key[11] + 484390306) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x4C:
            v22 = 0x8317C70B % a5; v23 = (key[162] - 1800534563) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x55:
            v22 = 0x87608BAA % a5; v23 = (key[197] - 828274828) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x5B:
            v22 = 0xF5813C78 % a5; v23 = (key[91] - 27038030) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x64:
            v22 = 0xB2A92403 % a5; v23 = (key[186] - 1968239979) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x68:
            v22 = 0xE24775B7 % a5; v23 = (key[158] - 912193047) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x6A:
            v22 = 0xC9A109E9 % a5; v23 = (key[8] + 859017131) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x70:
            v22 = 0x141005DF % a5; v23 = (key[38] + 1402886993) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x71:
            v22 = 0x1722C926 % a5; v23 = (key[81] + 662704336) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x81:
            v22 = 0x55B4BF36 % a5; v23 = (key[33] + 1851275104) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x84:
            v22 = 0xC9F378A3 % a5; v23 = (key[218] + 2083324981) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x86:
            v22 = 0x7C2D0435 % a5; v23 = (key[36] - 425837481) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x8B:
            v22 = 0x499CF228 % a5; v23 = (key[75] + 1047286242) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x8F:
            v22 = 0x1DB23F6C % a5; v23 = (key[127] + 1300212038) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0x90:
            v22 = 0xBE2C907F % a5; v23 = (key[70] - 59753743) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xA1:
            v22 = 0xB2AC8756 % a5; v23 = (key[193] + 2077966464) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xAC:
            v22 = 0x33450EB % a5; v23 = (key[2] + 1177673405) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xB3:
            v22 = 0xC0A82310 % a5; v23 = (key[147] + 1175407114) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xB4:
            v22 = 0xD0AE7593 % a5; v23 = (key[10] + 465660069) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xC0:
            v22 = 0x9652FE6F % a5; v23 = (key[118] - 625764255) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xC2:
            v22 = 0xDAB39861 % a5; v23 = (key[160] - 858041885) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xC7:
            v22 = 0x123FBC64 % a5; v23 = (key[151] + 492686846) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xCF:
            v22 = 0x4F977DAC % a5; v23 = (key[191] - 1227302522) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xD1:
            v22 = 0xB6D8D986 % a5; v23 = (key[49] + 973972528) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xDB:
            v22 = 0xF758B0F8 % a5; v23 = (key[219] - 1001748686) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xE3:
            v22 = 0x104842C0 % a5; v23 = (key[131] - 2133858502) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xEE:
            v22 = 0x1788E9FD % a5; v23 = (key[204] - 351104929) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xF1:
            v22 = 0xDE6529A6 % a5; v23 = (key[209] - 1643547312) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xF2:
            v22 = 0xC0F939D1 % a5; v23 = (key[80] + 153321171) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
        elif op == 0xF4:
            v22 = 0x9237ED3 % a5; v23 = (key[74] - 23020571) % a5
            seed[v22], seed[v23] = seed[v23], seed[v22]
            
        # === LABEL_6 类型: 复合减法交换 ===
        elif op == 0x01:
            v10 = 0x9C6BBEB6 % a5; v11 = (key[161] + 1150497504) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x1E:
            v10 = 0x78D09F6D % a5; v11 = (key[124] + 42824015) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x23:
            v10 = 0xAE3CFC00 % a5; v11 = (key[195] + 346843770) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x26:
            v10 = 0xCDD7C755 % a5; v11 = (key[196] + 1482954871) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x34:
            v10 = 0x25812313 % a5; v11 = (key[138] - 140148187) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x37:
            v10 = 0x9636EC54 % a5; v11 = (key[199] - 859308690) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x41:
            v10 = 0x33E89EF6 % a5; v11 = (key[225] + 1376851232) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x42:
            v10 = 0xB8819E1 % a5; v11 = (key[32] - 756031645) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x50:
            v10 = 0xB5338B3F % a5; v11 = (key[6] + 378342321) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x58:
            v10 = 0x1298D867 % a5; v11 = (key[142] - 506133991) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x59:
            v10 = 0xEB0C718E % a5; v11 = (key[25] - 176079752) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x61:
            v10 = 0x86E0C716 % a5; v11 = (key[129] - 1399357888) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x65:
            v10 = 0x41C4FEBA % a5; v11 = (key[149] - 22539516) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x74:
            v10 = 0xC08DAC53 % a5; v11 = (key[202] - 573024923) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x76:
            v10 = 0xDDD85565 % a5; v11 = (key[148] - 1981835513) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x77:
            v10 = 0xDD7B7294 % a5; v11 = (key[7] - 1950698066) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x78:
            v10 = 0x89DF9707 % a5; v11 = (key[174] + 373470649) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x7A:
            v10 = 0x1642B5B9 % a5; v11 = (key[152] + 57612795) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x82:
            v10 = 0x3F74B921 % a5; v11 = (key[96] - 906790749) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x91:
            v10 = 0x4D7FA946 % a5; v11 = (key[241] - 1957629456) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x93:
            v10 = 0x8B50F1F0 % a5; v11 = (key[243] + 2122944490) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x94:
            v10 = 0xB44788F3 % a5; v11 = (key[234] - 1098770683) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x98:
            v10 = 0xA00065A7 % a5; v11 = (key[206] + 920320345) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x99:
            v10 = 0x6C1AC9CE % a5; v11 = (key[89] + 1910265528) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x9A:
            v10 = 0x36DAF959 % a5; v11 = (key[184] + 901937819) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0x9D:
            v10 = 0x77415AF2 % a5; v11 = (key[237] + 614338812) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0xA0:
            v10 = 0xC1C35BCF % a5; v11 = (key[86] + 1377165505) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0xA7:
            v10 = 0x7D8C8944 % a5; v11 = (key[247] - 1563688482) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0xAF:
            v10 = 0x8F2368C % a5; v11 = (key[31] - 224110234) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0xC1:
            v10 = 0x44101F76 % a5; v11 = (key[97] - 307717728) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0xC3:
            v10 = 0xEDA899A0 % a5; v11 = (key[227] - 788663014) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0xC5:
            v10 = 0xD0FDF51A % a5; v11 = (key[117] + 306166884) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0xC8:
            v10 = 0xEC9DF997 % a5; v11 = (key[254] - 54612791) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0xCA:
            v10 = 0xFCBEACC9 % a5; v11 = (key[104] + 1038698891) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0xD5:
            v10 = 0x295D42A % a5; v11 = (key[69] - 1493888012) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0xE6:
            v10 = 0x6CD05115 % a5; v11 = (key[132] + 1075245111) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0xE8:
            v10 = 0x4016F037 % a5; v11 = (key[30] + 1974491241) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0xE9:
            v10 = 0x28556A1E % a5; v11 = (key[105] + 2144106888) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
        elif op == 0xED:
            v10 = 0x17971442 % a5; v11 = (key[253] - 710273844) % a5
            v14 = (seed[v11] - 1) & 0xFF
            seed[v10] = (seed[v10] - v14) & 0xFF
            seed[v11] = v14
            
        # === LABEL_264/LABEL_263 类型: 循环右移 ===
        elif op == 0x05:
            v15 = 1216305242 % a5; v16 = (key[181] - 4) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x0B:
            v15 = 477404584 % a5; v16 = (key[203] + 2) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x0C:
            v15 = 2107729355 % a5; v16 = (key[98] - 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x0D:
            v15 = (-1750247070 & 0xFFFFFFFF) % a5; v16 = (key[157] - 4) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x10:
            v15 = (-577059329 & 0xFFFFFFFF) % a5; v16 = (key[198] + 1) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x13:
            v15 = 2011385200 % a5; v16 = (key[115] + 2) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x1A:
            v15 = 1624853209 % a5; v16 = (key[56] + 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x1C:
            v15 = (-1160816613 & 0xFFFFFFFF) % a5; v16 = (key[114] - 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x1D:
            v15 = (-344931726 & 0xFFFFFFFF) % a5; v16 = (key[109] - 4) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x24:
            v15 = 476031683 % a5; v16 = (key[122] - 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x28:
            v15 = 1482954871 % a5; v16 = (key[94] + 1) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x2D:
            v15 = 1142873986 % a5; v16 = (key[61] - 4) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x2E:
            v15 = 95324221 % a5; v16 = (key[12] - 1) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x32:
            v15 = (-1105966063 & 0xFFFFFFFF) % a5; v16 = (key[144] + 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x38:
            v15 = (-1723586105 & 0xFFFFFFFF) % a5; v16 = (key[110] + 1) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x39:
            v15 = (-859308690 & 0xFFFFFFFF) % a5; v16 = key[121] & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x47:
            v15 = 40292324 % a5; v16 = (key[23] - 2) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x49:
            v15 = 547978622 % a5; v16 = key[73] & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x4E:
            v15 = (-1800534563 & 0xFFFFFFFF) % a5; v16 = (key[44] - 1) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x52:
            v15 = 378342321 % a5; v16 = (key[176] + 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x5A:
            v15 = (-506133991 & 0xFFFFFFFF) % a5; v16 = (key[120] + 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x5D:
            v15 = (-27038030 & 0xFFFFFFFF) % a5; v16 = (key[173] - 4) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x5E:
            v15 = (-1166435667 & 0xFFFFFFFF) % a5; v16 = (key[188] - 1) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x60:
            v15 = (-1970256241 & 0xFFFFFFFF) % a5; v16 = (key[22] + 1) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x63:
            v15 = (-1399357888 & 0xFFFFFFFF) % a5; v16 = (key[3] + 2) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x6C:
            v15 = 859017131 % a5; v16 = (key[194] - 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x6D:
            v15 = (-944350270 & 0xFFFFFFFF) % a5; v16 = (key[125] - 4) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x72:
            v15 = 1402886993 % a5; v16 = (key[208] + 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x7C:
            v15 = 57612795 % a5; v16 = (key[210] - 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x7D:
            v15 = (-961479470 & 0xFFFFFFFF) % a5; v16 = (key[77] - 4) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x85:
            v15 = (-1203732262 & 0xFFFFFFFF) % a5; v16 = (key[53] - 4) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x87:
            v15 = (-1923307996 & 0xFFFFFFFF) % a5; v16 = (key[87] - 2) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0x9E:
            v15 = 123786733 % a5; v16 = (key[252] - 1) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xA5:
            v15 = (-1995386118 & 0xFFFFFFFF) % a5; v16 = (key[213] - 4) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xAA:
            v15 = 1306235177 % a5; v16 = (key[72] + 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xAB:
            v15 = 480104264 % a5; v16 = (key[235] + 2) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xAD:
            v15 = (-825681918 & 0xFFFFFFFF) % a5; v16 = (key[189] - 4) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xB1:
            v15 = (-224110234 & 0xFFFFFFFF) % a5; v16 = key[145] & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xB7:
            v15 = 1184708820 % a5; v16 = (key[71] - 2) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xB8:
            v15 = (-1713159097 & 0xFFFFFFFF) % a5; v16 = (key[238] + 1) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xBA:
            v15 = (-272249607 & 0xFFFFFFFF) % a5; v16 = (key[216] + 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xBC:
            v15 = 226290491 % a5; v16 = (key[18] - 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xBF:
            v15 = (-1940934628 & 0xFFFFFFFF) % a5; v16 = (key[111] - 2) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xC9:
            v15 = 492686846 % a5; v16 = key[201] & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xD3:
            v15 = 973972528 % a5; v16 = (key[51] + 2) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xD6:
            v15 = 1094601285 % a5; v16 = (key[244] - 1) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xD9:
            v15 = 1158701582 % a5; v16 = key[153] & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xDA:
            v15 = (-1322569575 & 0xFFFFFFFF) % a5; v16 = (key[248] + 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xDD:
            v15 = (-1001748686 & 0xFFFFFFFF) % a5; v16 = (key[45] - 4) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xE0:
            v15 = 124170511 % a5; v16 = (key[150] + 1) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xE7:
            v15 = 41828228 % a5; v16 = (key[55] - 2) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xF5:
            v15 = (-823841206 & 0xFFFFFFFF) % a5; v16 = (key[229] - 4) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xFC:
            v15 = 1455881339 % a5; v16 = (key[82] - 3) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xFD:
            v15 = (-866953902 & 0xFFFFFFFF) % a5; v16 = (key[205] - 4) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xFE:
            v15 = (-1110677811 & 0xFFFFFFFF) % a5; v16 = (key[92] - 1) & 7
            seed[v15] = ror8(seed[v15], v16)
        elif op == 0xFF:
            v15 = 1182195292 % a5; v16 = (key[175] - 2) & 7
            seed[v15] = ror8(seed[v15], v16)
    
    return bytes(seed)


with open("Hotfix.dll", "rb") as f:
    data = f.read()

# 256 bytes
key = data[16:272]
# 16 bytes  offset 0x460
seed = data[1120:1136]
sbox = bytes([0xFF - i for i in range(256)])

print(f"Key 32: {key[:32].hex()}")
print(f"Seed offset 1120: {seed.hex()}")
print(f"S-Box 16: {sbox[:16].hex()}")

result = sub_18064D630(sbox, key, seed)

print(f"输出: {result.hex()}")
print(f"期望: {b'Hello, HybridCLR'.hex()}")

if result == b"Hello, HybridCLR":
    print("yes]")
else:
    print("no")
    seed_dbg = bytearray(seed)
    a5 = 16
    for v9 in range(10):
        op = sbox[v9]
        old = bytes(seed_dbg)
        print(f"  step {v9}: op=0x{op:02X}, seed={seed_dbg.hex()}")
        