 

//بِسْمِ اللهِ الرَّحْمنِ الرَّحِيم   
// Dengan menyebut Nama ALLAH SWT 

#define DXL_BUS_SERIAL1 1
//#define DXL_BUS_SERIAL3 3  //Dynamixel on Serial3(USART3)  <-OpenCM 485EXP
/* Dynamixel ID defines */
// i ID servo evvi
word id[28]={5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32};
int speed=0; 
int speedmax=1023;
int ready[28];
int goal=512;
int counter =0;
int data=0;
int dc=0; 
int hit=0;
int tanda =0;
int buttonpin = 15;
int buttonstate =0; 
int stoptari = 3009;
int stopjalan = 449;



////////////////////////////////////////////// DERAJAT KAKI/////////////////////////////////////////
//posisi Ready
//       id            5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32
//                     0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25  26  27
////////////////////////////////////////////// DERAJAT KAKI/////////////////////////////////////////
//posisi Ready
//       id            5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32
//                     0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25  26  27
word posreadyori[28]={1948,2148,2065,1978,2390,1714,1411,2680,1729,2334,2057,2016,512,552,252,812,362,412,512,812,512,412,612,512,612,512,492,452};

//       id         5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32
//                  0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25  26  27
word posready[28]={1948,2148,2065,1978,2390,1714,1411,2680,1729,2334,2057,2016,512,552,252,812,362,412,512,812,512,412,612,512,612,512,492,452};

//ready to kanan
//       id           5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//                    0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25
word Rtokanan_0[28]={1948,2148,2109,1978,2301,1714,1588,2680,1760,2334,2200,2160,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
word Rtokanan_1[28]={1948,2148,2194,1978,2666,1714,1283,2680,1826,2334,2227,2184,512,600,600,745,277,511,517,771,312,648,649,512,620,512,450,540};
word Rtokanan_2[28]={1948,2148,2141,1978,2521,1714,1562,2680,1998,2334,2221,2184,512,700,700,743,287,512,540,773,313,675,648,512,620,512,450,540};
word Rtokanan_3[28]={1948,2148,2135,1978,2498,1714,1583,2680,1950,2368,2136,2058,512,700,700,743,287,512,540,773,313,675,648,512,620,512,450,540};



//kanan to kiri
//       id              5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//                       0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25
word kanantokiri_0[28]={1948,2148,2065,1979,2389,1981,1410,2498,1715,2447,1910,1880,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
word kanantokiri_1[28]={1948,2148,2065,1860,2389,1396,1410,2893,1715,2312,1910,1877,512,812,212,662,362,512,512,512,512,512,512,352,652,512,512,432};
word kanantokiri_2[28]={1948,2148,2065,1905,2389,1626,1410,2469,1715,2109,1910,1860,512,812,212,552,452,512,512,612,412,512,512,652,402,512,512,462};
word kanantokiri_3[28]={1948,2148,2065,1898,2389,1546,1410,2621,1695,2158,2000,1934,512,812,212,502,512,512,512,612,412,512,512,652,402,512,512,492};



 
//kiri to kanan
//       id              5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//                       0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25
word kiritokanan_0[28]={1948,2148,2103,1978,2123,1714,1666,2680,1677,2344,2179,2160,512,812,212,552,452,512,512,412,612,512,512,402,602,512,512,552};
word kiritokanan_1[28]={1948,2148,2194,1978,2666,1714,1283,2680,1826,2344,2227,2184,512,812,212,602,402,512,512,412,612,512,512,402,602,512,512,492};
word kiritokanan_2[28]={1948,2148,2141,1978,2521,1714,1562,2680,1998,2344,2221,2184,512,812,212,602,402,512,512,512,512,512,512,402,602,512,512,462};
word kiritokanan_3[28]={1948,2148,2135,1978,2498,1714,1583,2680,1950,2368,2136,2058,512,812,212,652,352,512,512,512,512,512,512,402,602,512,512,432};


//kanan to R
//       id           5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//                    0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25
word kanantoR_0[28]={1948,2148,2065,1979,2389,1981,1410,2498,1700,2447,1910,1880,512,512,512,763,274,512,510,772,312,603,621,512,620,512,450,540};
word kanantoR_1[28]={1948,2148,2065,1875,2389,1658,1410,2813,1700,2442,1910,1855,512,512,512,745,277,511,517,771,312,648,649,512,620,512,450,540};
word kanantoR_2[28]={1948,2148,2065,1904,2389,1820,1410,2610,1700,2392,1910,1873,512,512,512,743,287,512,540,773,313,675,648,512,620,512,450,540};
word kanantoR_3[28]={1948,2148,2065,1978,2390,1714,1411,2680,1726,2334,2057,2016,512,512,512,743,287,512,540,773,313,675,648,512,620,512,450,540};


//kiri to R
//       id          5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//                   0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25
word kiritoR_0[28]={1948,2148,2103,1978,2123,1714,1666,2680,1677,2334,2179,2160,512,812,212,552,452,512,512,412,612,512,512,402,602,512,512,552};
word kiritoR_1[28]={1948,2148,2157,1978,2409,1714,1280,2680,1559,2334,2216,2184,512,812,212,602,402,512,512,412,612,512,512,402,602,512,512,492};
word kiritoR_2[28]={1948,2148,2167,1978,2321,1714,1477,2680,1697,2334,2220,2184,512,812,212,602,402,512,512,512,512,512,512,402,602,512,512,462};
word kiritOR_3[28]={1948,2148,2065,1978,2390,1714,1411,2680,1729,2334,2057,2016,512,812,212,652,352,512,512,512,512,512,512,402,602,512,512,432};


//        id            5     6   7    8    9   10   11   12   13   14   15   16   17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32
//JINJIT                   0     1   2    3    4    5    6    7    8    9   10   11   12  13  14  15  16  17  18  19  20  21  22  23  24  25  26  27
//        id               5     6   7    8    9   10   11   12   13   14   15   16   17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32
word jongkokkanan_1[28]={1948,2148,1877,1779,2575,1523,1058,3039,1565,2504,1862,1817,512,512,512,763,274,512,510,772,312,603,621,512,620,512,450,540};
word jongkokkiri_2[28]={1948,2148,2309,2196,2575,1524,1058,3040,1565,2505,2270,2210,512,512,512,763,274,512,510,772,312,603,621,512,620,512,450,540};

//        id         5     6   7    8    9   10   11   12   13   14   15   16   17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32
word jongkok_1[28]={1948,2148,2065,1978,2390,1714,1411,2680,1729,2334,2057,2016,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
word jongkok_2[28]={1948,2148,2063,1977,2575,1524,1058,3040,1565,2505,2056,2015,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
//KANAN ATAS
//        id               5     6   7    8    9   10   11   12   13   14   15   16   17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32
//                         0     1   2    3    4    5    6    7    8    9   10   11   12  13  14  15  16  17  18  19  20  21  22  23  24  25  26  27
word kanantokiriT1_0[28]={2073,2040,2034,1940,2120,2168,1636,2123,1759,2256,1899,1867,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
word kanantokiriT1_1[28]={2073,2040,2034,1930,2120,1609,1636,2715,1759,2291,1899,1928,512,812,212,662,362,512,512,512,512,512,512,352,652,512,512,432};
word kanantokiriT1_2[28]={2073,2040,2034,1945,2120,1847,1636,2241,1759,2049,1899,1910,512,812,212,552,452,512,512,612,412,512,512,652,402,512,512,462};
word kanantokiriT1_3[28]={2073,2040,2034,1942,2120,1678,1636,2499,1759,2165,2041,1984,512,812,212,502,512,512,512,612,412,512,512,652,402,512,512,492};

//word jongkok1   [28]={2048,2048,2085,2049,2511,1758,1401,2675,1862,2438,2072,2097,512,712,512,704,312,522,812,663,212,1001,112,398,712,412,512,512}; //nunduk
//word jongkok2   [28]={2055,2052,2072,2054,2780,1468,1138,3007,1776,2537,2072,2097,512,812,512,688,312,522,812,541,312,1001,412,695,712,512,512,512};

//        id        5     6   7    8    9   10   11   12   13   14   15   16   17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32
word geol1   [28]={1948,2148,1969,1881,2389,1714,1411,2679,1727,2365,1974,1927,512,512,312,712,320,212,502,812,361,912,23,312,626,612,512,512};
word geol2   [28]={1948,2148,2250,2152,2389,1714,1411,2679,1740,2303,2212,2153,512,512,212,712,336,212,502,712,483,612,23,312,365,512,512,512};
//

//       id           5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30

word ERISAKANAN1[28]={1948,2148,2065,1976,2482,1623,1204,2888,1593,2475,2056,2015,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
word ERISAKANAN2[28]={1948,2148,1969,1881,2389,1714,1411,2679,1727,2365,1974,1927,512,812,212,662,362,512,512,512,512,512,512,352,652,512,512,432};
word ERISAKANAN3[28]={1948,2148,2065,1976,2482,1623,1204,2888,1593,2475,2056,2015,512,812,212,552,452,512,512,612,412,512,512,652,402,512,512,462};
word ERISAKANAN4[28]={1948,2148,2065,1978,2390,1714,1411,2680,1729,2334,2057,2016,512,812,212,502,512,512,512,612,412,512,512,652,402,512,512,492};



//       id          5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30

word ERISAKIR1[28]={1948,2148,2065,1976,2482,1623,1204,2888,1616,2454,2056,2015,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
word ERISAKIR2[28]={1948,2148,2250,2152,2389,1714,1411,2679,1740,2303,2212,2153,512,812,212,662,362,512,512,512,512,512,512,352,652,512,512,432};
word ERISAKIR3[28]={1948,2148,2065,1976,2482,1623,1204,2888,1616,2454,2056,2015,512,812,212,552,452,512,512,612,412,512,512,652,402,512,512,462};
word ERISAKIR4[28]={1948,2148,2065,1978,2390,1714,1411,2680,1729,2334,2057,2016,512,812,212,502,512,512,512,612,412,512,512,652,402,512,512,492};



//       id          5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
word ROTASIKANAN1[28]={1948,2081,2075,1978,2304,1714,1547,2680,1686,2400,2151,2160,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
word ROTASIKANAN2[28]={2300,2081,2058,1978,2351,1714,1492,2680,1764,2400,2202,2160,512,600,600,745,277,511,517,771,312,648,649,512,620,512,450,540};
word ROTASIKANAN3[28]={2300,2081,2061,1978,2381,1714,1416,2680,1702,2400,2093,2085,512,700,700,743,287,512,540,773,313,675,648,512,620,512,450,540};
word ROTASIKANAN4[28]={2300,2081,2061,1962,2381,1796,1415,2580,1609,2338,1908,1890,512,700,700,743,287,512,540,773,313,675,648,512,620,512,450,540};
word ROTASIKANAN5[28]={2300,2081,2061,1957,2381,1687,1415,2778,1609,2481,1908,1889,512,700,700,743,287,512,540,773,313,675,648,512,620,512,450,540};
word ROTASIKANAN6[28]={1948,2081,2065,1942,2389,1796,1410,2569,1714,2318,1924,1870,512,512,512,743,287,512,540,773,313,675,648,512,620,512,450,540};
word ROTASIKANAN7[28]={1948,2081,2065,1978,2390,1714,1411,2680,1687,2400,2057,2016,512,512,512,743,287,512,540,773,313,675,648,512,620,512,450,540};

//       id          5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
word ROTASIKIRI1[28]={1948,2081,2065,1950,2389,1783,1410,2606,1714,2358,1881,1899,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
word ROTASIKIRI2[28]={1948,1731,2065,1950,2389,1783,1410,2606,1714,2358,1891,1899,512,600,600,745,277,511,517,771,312,648,649,512,620,512,450,540};
word ROTASIKIRI3[28]={1948,1731,2065,1973,2389,1734,1410,2700,1714,2401,2000,1988,512,700,700,743,287,512,540,773,313,675,648,512,620,512,450,540};
word ROTASIKIRI4[28]={1948,1731,2048,1950,2324,1723,1579,2606,1811,2430,2181,2131,512,700,700,743,287,512,540,773,313,675,648,512,620,512,450,540};
word ROTASIKIRI5[28]={1948,1731,2066,1950,2493,1723,1257,2606,1654,2430,2125,2131,512,700,700,743,287,512,540,773,313,675,648,512,620,512,450,540};
word ROTASIKIRI6[28]={1948,2081,2090,1978,2344,1714,1435,2680,1681,2385,2107,2122,512,512,512,743,287,512,540,773,313,675,648,512,620,512,450,540};
word ROTASIKIRI7[28]={1948,2081,2065,1978,2390,1714,1411,2680,1687,2400,2057,2016,512,512,512,743,287,512,540,773,313,675,648,512,620,512,450,540};




//ready to kanan TURUN
//       id            5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//                     0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25
word RtokananT_0[28]={1958,2081,2075,1978,2304,1714,1547,2680,1686,2340,2151,2160,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
word RtokananT_1[28]={1958,2081,2146,1978,2596,1714,1476,2680,1898,2340,2196,2160,512,600,600,745,277,511,517,771,312,648,649,512,620,512,450,540};
word RtokananT_2[28]={1958,2081,2090,1978,2518,1714,1611,2680,1940,2340,2158,2160,512,700,700,743,287,512,540,773,313,675,648,512,620,512,450,540};
word RtokananT_3[28]={1958,2081,2062,1978,2554,1714,1550,2680,1948,2340,2088,2048,512,700,700,743,287,512,540,773,313,675,648,512,620,512,450,540};

//kanan to kiri TURUN
//       id               5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//                        0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25
word kanantokiriT_0[28]={1948,2081,2065,1981,2389,1988,1410,2495,1755,2553,1910,1947,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
word kanantokiriT_1[28]={1948,2081,2065,1957,2389,1439,1410,2796,1755,2333,1905,1876,512,812,212,662,362,512,512,512,512,512,512,352,652,512,512,432};
word kanantokiriT_2[28]={1948,2081,2065,1958,2389,1576,1410,2594,1755,2233,1910,1894,512,812,212,552,452,512,512,612,412,512,512,652,402,512,512,462};
word kanantokiriT_3[28]={1948,2081,2065,1970,2389,1530,1410,2689,1755,2249,2008,2001,512,812,212,502,512,512,512,612,412,512,512,652,402,512,512,492};


//kiri to kanan TURUN
//       id               5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//                        0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25
word kiritokananT_0[28]={1958,2081,2046,1978,2129,1714,1650,2680,1616,2340,2115,2160,512,812,212,552,452,512,512,412,612,512,512,402,602,512,512,552};
word kiritokananT_1[28]={1958,2081,2140,1978,2723,1714,1224,2680,1816,2340,2191,2160,512,812,212,602,402,512,512,412,612,512,512,402,602,512,512,492};
word kiritokananT_2[28]={1958,2081,2090,1978,2518,1714,1611,2680,1940,2340,2158,2160,512,812,212,602,402,512,512,512,512,512,512,402,602,512,512,462};
word kiritokananT_3[28]={1958,2081,2062,1978,2554,1714,1550,2680,1948,2340,2088,2048,512,812,212,652,352,512,512,512,512,512,512,402,602,512,512,432};

//kanan to R TURUN
//       id           5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//                    0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25
word kanantoRT_0[28]={1948,2081,2065,1981,2389,1988,1410,2495,1690,2553,1896,1947,512,512,512,763,274,512,510,772,312,603,621,512,620,512,450,540};
word kanantoRT_1[28]={1948,2081,2065,1934,2389,1731,1410,2810,1690,2569,1896,1897,512,512,512,745,277,511,517,771,312,648,649,512,620,512,450,540};
word kanantoRT_2[28]={1948,2081,2065,1942,2389,1796,1410,2569,1690,2318,1924,1870,512,512,512,743,287,512,540,773,313,675,648,512,620,512,450,540};
word kanantoRT_3[28]={1948,2081,2065,1978,2390,1714,1411,2680,1700,2400,2057,2016,512,512,512,743,287,512,540,773,313,675,648,512,620,512,450,540};


//ready to kanan NAIK
//       id             5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//                      0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25
word RtokananN_0[28]={1958,2081,2075,1978,2304,1714,1547,2680,1686,2400,2151,2160,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
word RtokananN_1[28]={1958,2081,2146,1978,2596,1714,1476,2680,1898,2400,2196,2160,512,600,600,745,277,511,517,771,312,648,649,512,620,512,450,540};
word RtokananN_2[28]={1958,2081,2090,1978,2518,1714,1611,2680,1940,2400,2158,2160,512,700,700,743,287,512,540,773,313,675,648,512,620,512,450,540};
word RtokananN_3[28]={1958,2081,2062,1978,2554,1714,1550,2680,1948,2400,2088,2048,512,700,700,743,287,512,540,773,313,675,648,512,620,512,450,540};


//kanan to kiri
//       id                 5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//                       0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25
word kanantokiriN1_0[28]={1948,2148,2065,1979,2389,1981,1410,2498,1670,2447,1910,1880,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
word kanantokiriN1_1[28]={1948,2148,2065,1860,2389,1396,1410,2893,1670,2312,1910,1877,512,812,212,662,362,512,512,512,512,512,512,352,652,512,512,432};
word kanantokiriN1_2[28]={1948,2148,2065,1905,2389,1626,1410,2469,1670,2109,1910,1860,512,812,212,552,452,512,512,612,412,512,512,652,402,512,512,462};
word kanantokiriN1_3[28]={1948,2148,2065,1898,2389,1546,1410,2621,1660,2158,2000,1934,512,812,212,502,512,512,512,612,412,512,512,652,402,512,512,492};



 
//kiri to kanan
//       id                 5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//                         0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25
word kiritokananN1_0[28]={1948,2148,2103,1978,2123,1714,1666,2680,1677,2369,2179,2160,512,812,212,552,452,512,512,412,612,512,512,402,602,512,512,552};
word kiritokananN1_1[28]={1948,2148,2194,1978,2666,1714,1283,2680,1826,2369,2227,2184,512,812,212,602,402,512,512,412,612,512,512,402,602,512,512,492};
word kiritokananN1_2[28]={1948,2148,2141,1978,2521,1714,1562,2680,1998,2369,2221,2184,512,812,212,602,402,512,512,512,512,512,512,402,602,512,512,462};
word kiritokananN1_3[28]={1948,2148,2135,1978,2498,1714,1583,2680,1950,2368,2136,2058,512,812,212,652,352,512,512,512,512,512,512,402,602,512,512,432};

//kanan to kiri
//       id               5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//    
word kanantokiriN_0[28]={1948,2148,2065,1979,2389,1981,1410,2498,1685,2447,1910,1880,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
word kanantokiriN_1[28]={1948,2148,2065,1860,2389,1396,1410,2893,1685,2312,1910,1877,512,812,212,662,362,512,512,512,512,512,512,352,652,512,512,432};
word kanantokiriN_2[28]={1948,2148,2065,1905,2389,1626,1410,2469,1685,2109,1910,1860,512,812,212,552,452,512,512,612,412,512,512,652,402,512,512,462};
word kanantokiriN_3[28]={1948,2148,2065,1898,2389,1546,1410,2621,1680,2158,2000,1934,512,812,212,502,512,512,512,612,412,512,512,652,402,512,512,492};



 
//kiri to kanan
//       id               5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//                       0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25
word kiritokananN_0[28]={1948,2148,2103,1978,2123,1714,1666,2680,1677,2354,2179,2160,512,812,212,552,452,512,512,412,612,512,512,402,602,512,512,552};
word kiritokananN_1[28]={1948,2148,2194,1978,2666,1714,1283,2680,1826,2354,2227,2184,512,812,212,602,402,512,512,412,612,512,512,402,602,512,512,492};
word kiritokananN_2[28]={1948,2148,2141,1978,2521,1714,1562,2680,1998,2354,2221,2184,512,812,212,602,402,512,512,512,512,512,512,402,602,512,512,462};
word kiritokananN_3[28]={1948,2148,2135,1978,2498,1714,1583,2680,1950,2368,2136,2058,512,812,212,652,352,512,512,512,512,512,512,402,602,512,512,432};


//kanan to kiri
//       id               5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//    
word kanantokiriB_0[28]={1948,2148,2065,1979,2389,1981,1410,2498,1685,2447,1910,1880,512,812,212,712,312,512,512,512,512,512,512,312,712,512,512,412};
word kanantokiriB_1[28]={1948,2148,2065,1860,2389,1396,1410,2893,1685,2312,1910,1877,512,812,212,662,362,512,512,512,512,512,512,352,652,512,512,432};
word kanantokiriB_2[28]={1948,2148,2065,1905,2389,1626,1410,2469,1685,2109,1910,1860,512,812,212,552,452,512,512,612,412,512,512,652,402,512,512,462};
word kanantokiriB_3[28]={1948,2148,2065,1898,2389,1546,1410,2621,1680,2158,2000,1934,512,812,212,502,512,512,512,612,412,512,512,652,402,512,512,492};



 
//kiri to kanan
//       id               5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30
//                       0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25
word kiritokananB_0[28]={2020,2148,2103,1978,2123,1714,1666,2680,1677,2354,2179,2160,512,812,212,552,452,512,512,412,612,512,512,402,602,512,512,552};
word kiritokananB_1[28]={2020,2148,2194,1978,2666,1714,1283,2680,1826,2354,2227,2184,512,812,212,602,402,512,512,412,612,512,512,402,602,512,512,492};
word kiritokananB_2[28]={2020,2148,2141,1978,2521,1714,1562,2680,1998,2354,2221,2184,512,812,212,602,402,512,512,512,512,512,512,402,602,512,512,462};
word kiritokananB_3[28]={2020,2148,2135,1978,2498,1714,1583,2680,1950,2368,2136,2058,512,812,212,652,352,512,512,512,512,512,512,402,602,512,512,432};

// SYNCPAGE==========================================
word SyncPage1[45]=
{ 
  // ID, Derajat, Speed
  id[0],0,speedmax,
  id[1],0,speedmax,  
  id[2],0,speedmax,  
  id[3],0,speedmax,  
  id[4],0,speedmax, 
  id[5],0,speedmax,  
  id[6],0,speedmax, 
  id[7],0,speedmax,  
  id[8],0,speedmax, 
  id[9],0,speedmax,  
  id[10],0,speedmax,  
  id[11],0,speedmax,  //bawah (kaki)^ 
  id[12],0,speedmax,  //pinggang
  id[13],0,300,       //
  id[14],0,300        //
};
word SyncPage2[39]=
{
  id[15],0,speedmax,  //
  id[16],0,speedmax,  //
  id[17],0,speedmax,  //
  id[18],0,speedmax,  //
  id[19],0,speedmax,  //
  id[20],0,speedmax,  //
  id[21],0,speedmax,  //
  id[22],0,speedmax,  //
  id[23],0,speedmax,  //
  id[24],0,speedmax,  //tangan^
  id[25],0,speedmax,  //
  id[26],0,speedmax,  //
  id[27],0,speedmax   //kepala^
}; 

word  GoalPos[28], PrevGoalPos[28];
word wGoalPos[28];


Dynamixel Dxl(DXL_BUS_SERIAL1);
Dynamixel Dxl1(DXL_BUS_SERIAL1);

void setup() {  
  pinMode(23,OUTPUT);
  pinMode(24,OUTPUT);
  pinMode(BOARD_LED_PIN, OUTPUT);
  Serial2.begin(38400);
  Serial3.begin(38400);
  for (int i=0;i<28;i++)
  {
    PrevGoalPos[i]=posready[i];
  }
    // Dynamixel 2.0 Baudrate -> 0: 9600, 1: 57600, 2: 115200, 3: 1Mbps 
  Dxl.begin(3);
  Dxl1.begin(3);
  Dxl.setPacketType(DXL_PACKET_TYPE1);
  for (int i=0;i<15;i++)
  {
    Dxl.maxTorque(id[i],1023); // it has maxtorque for weak movement
    Dxl.jointMode(id[i]); //jointMode() is to use position mode
  }
  Dxl1.setPacketType(DXL_PACKET_TYPE2);
  for (int i=15;i<28;i++)
  {
    Dxl1.jointMode(id[i]);
  }
  pinMode(buttonpin,INPUT);
  //--------------------------------------------------------------------------------
  if (counter == 0 && data == 0)
 {
    for (int i=0; i <28;i++)
     {
       posready[i]= posreadyori[i];
     }
     MotionPagePlay(posready, 5000, 0);
  }
   delay(100);  
}

void loop() 
{
 char text1;
 
awal:  
  buttonstate=digitalRead(buttonpin);
//  SerialUSB.println(buttonstate);
 //////////////////////////////////////////// bluetooth 

if (Serial2.available()){
      data = Serial2.read();
}
     
     

 Dxl.setPacketType(DXL_PACKET_TYPE1);
Dxl1.setPacketType(DXL_PACKET_TYPE2);
SerialUSB.println(text1);

////////////////////////////////////////////////////////////////////////               START              ///////////////////////////
///////////////////////////////////////////////////////////////////////////////////ZONA PEMBUKA///////////////////////////////////////
 ////////////////////////////////////////PASANG MASKER (counter 0)


  if (counter == 0 && data == 1)
{
//  Serial3.write(80);
      for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_2[i];
     }
     MotionPagePlay(posready,12000, 0);
     counter = 1; 
  goto awal;   
 }
     if (counter == 1 && data == 2)
{
      for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_1[i];
     }
     MotionPagePlay(posready,12000, 0);
  counter = 2; 
  goto awal;   
 }
 if (counter == 2 && data == 3)
{
    for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_2[i];
     }
     MotionPagePlay(posready,24000, 0); 
  counter = 3; 
  goto awal;   
}
if (counter == 3 && data == 4)
{
    for (int i=0;i<28;i++)
     {
       posready[i]= jongkokkanan_1[i];
     }
     MotionPagePlay(posready,10000, 0); 
  counter = 4; 
  goto awal;   
}
if (counter == 4 && data == 5)
{
    for (int i=0;i<28;i++)
     {
       posready[i]= jongkokkiri_2[i];
     }
     MotionPagePlay(posready,15000, 0); 
      for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_1[i];
     }
     MotionPagePlay(posready,12000, 3000);
  counter = 5; 
  goto awal;   
}
//if (counter == 4 && data == 5)
//{
////  Serial3.write(2);
//      for (int i=0;i<28;i++)
//     {
//       posready[i]= jongkok_2[i];
//     }
//     MotionPagePlay(posready,9000, 0);
//     counter = 4; 
//  goto awal;   
//}
//if (counter == 4 && data == 5)
//{
// 
//   for (int i=0;i<28;i++)
//     {
//       posready[i]= jongkok_1[i];
//     }
//     MotionPagePlay(posready,10000, 0);
//      counter = 5; 
//      goto awal;   
// }
   if (counter == 5 && data == 6)
{
//  Serial3.write(2);
    Rtokanan();
    kanantokiri();
    kiritokanan();
    kanantokiri();  
    kiritokanan();
    kanantokiri();  
//    kiritoR();
//    Rtokanan();
//    kanantokiri();  //NAIK
    kiritokanan();
    kanantokiri();  
    kiritokanan();
    kanantokiri();  
    kiritokanan();
    kanantoR();
  counter = 6; 
  goto awal;   
 }
// if (counter == 5 && data == 6)/////////////////////
//{
//    for (int i=0;i<28;i++)
//     {
//       posready[i]= jongkok_2[i];
//     }
//     MotionPagePlay(posready,12000, 0);
//    for (int i=0;i<28;i++)
//     {
//       posready[i]= jongkok_1[i];
//     }
//     MotionPagePlay(posready,12000, 0);
//  counter = 6; 
//  goto awal;   
//}

if (counter == 6 && data == 7)/////////////////////
{
    for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);

  counter = 7; 
  goto awal;   
 }
if (counter == 7 && data == 8)
{
      for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_1[i];
     }
     MotionPagePlay(posready,10000, 0);
  counter = 8; 
  goto awal;   
}
if (counter == 8 && data == 9)/////////////////////
{
    for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);
      for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);

  counter = 9; 
  goto awal;   
 }
 if (counter == 9 && data == 10)
{
      for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_2[i];
     }
     MotionPagePlay(posready,12000, 0);
  counter = 10; 
  goto awal;   
}
if (counter == 10 && data == 11)
{
      for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_1[i];
     }
     MotionPagePlay(posready,12000, 0);
  counter = 11; 
  goto awal;   
}

if (counter == 11 && data == 12)
{
//  Serial3.write(2);
    Rtokanan();
    kanantokiri();
    kiritokanan();
    kanantokiriN();
    kiritokananN();
//    kanantoR();
//    Rtokanan();//TURUN
    kanantokiri();
    kiritokananN();
    kanantokiriN();
    kiritokananN();
    kanantokiri();
    kiritokananN();
     kanantokiriN();
    kiritokananN();
    kanantoR();
  counter = 12; 
  goto awal;   
 }
 if (counter == 12 && data == 13)/////////////////////
{
   for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);
     counter = 13;
     goto awal ;
}   
 if (counter == 13 && data == 14)
{
    for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_2[i];
     }
     MotionPagePlay(posready,12000, 0);
  counter = 14; 
  goto awal;   
}
if (counter == 14 && data == 15)
{
    for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_1[i];
     }
     MotionPagePlay(posready,12000, 0);
  counter = 15; 
  goto awal;   
}
if (counter == 15 && data == 16)/////////////////////
{
   for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);
//      for (int i=0;i<28;i++)
//     {
//       posready[i]= geol1[i];
//     }
//     MotionPagePlay(posready,15000, 0);
//     
//     for (int i=0;i<28;i++)
//     {
//       posready[i]= geol2[i];
//     }
//     MotionPagePlay(posready,15000, 0);
//     for (int i=0;i<28;i++)
//     {
//       posready[i]= geol1[i];
//     }
//     MotionPagePlay(posready,15000, 0);
//     
//     for (int i=0;i<28;i++)
//     {
//       posready[i]= geol2[i];
//     }
//     MotionPagePlay(posready,15000, 0);
//
//for (int i=0;i<28;i++)
//     {
//       posready[i]= geol1[i];
//     }
//     MotionPagePlay(posready,15000, 0);
//     
//     for (int i=0;i<28;i++)
//     {
//       posready[i]= geol2[i];
//     }
//     MotionPagePlay(posready,15000, 0);

     for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_2[i];
     }
     MotionPagePlay(posready,10000, 0);  
   for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_1[i];
     }
     MotionPagePlay(posready,10000, 9000);  
  counter = 16; 
  goto awal;   
 }

 if (counter == 16 && data == 17)/////////////////////
{
//    RtokananN();
//    kanantokiriN();
//    kiritokanan();
//    kanantokiriN1();
//
//    kiritokananN1();
//    kanantokiriN1();
//    kiritokananN();
//    kanantokiriN();
//    kiritokanan();
//    kanantokiri();
////    kiritoR();
////    Rtokanan();
////    kanantokiriN();
//    kiritokanan();
//    kanantokiri();
//    kiritokananN();
//    kanantoR();
    Rtokanan();
    kanantokiriN();
    kiritoR();
    counter = 17; 
  goto awal;   
 }
 
//    RtokananN();
//    kanantokiriN1();
//    kiritokananN1();
//    kanantokiriN();
//    kiritokananN();
//
//    kanantokiriN();
//    kiritokananN();
//    kanantokiriN();
//    kiritokananN();
//    kanantokiri();
//    kiritokanan();
//    kanantokiriN();
////    kiritoR();
////    Rtokanan();
////    kanantokiriN();
//    kiritokananN();
////    kanantokiriN();
////    kiritokananN();
//    kanantoR();
//
//  counter = 17; 
//  goto awal;   
// }
 if (counter == 17 && data == 18)/////////////////////
{
  for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_2[i];
     }
     MotionPagePlay(posready,10000, 0);  
   for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_1[i];
     }
     MotionPagePlay(posready,10000, 1000);  
  counter = 18; 
  goto awal;   
 }
  if (counter == 18 && data == 19)/////////////////////
{
   for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);

 for (int i=0;i<28;i++)
     {
       posready[i]= geol1[i];
     }
     MotionPagePlay(posready,15000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= geol2[i];
     }
     MotionPagePlay(posready,15000, 0);

//     for (int i=0;i<28;i++)
//     {
//       posready[i]= jongkok_2[i];
//     }
//     MotionPagePlay(posready,10000, 0);  
   for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_1[i];
     }
     MotionPagePlay(posready,10000, 0);  
  counter = 19; 
  goto awal;   
 }////////////////////////////////////////////////////
 if (counter == 19 && data == 20)
{
      Rtokanan();
    kanantokiri();
    kiritokanan();
    kanantokiri();
    kiritokanan();

    kanantokiriN();
    kiritokananB();
    kanantokiriN();
    kiritokananB();
    kanantokiri();
    kiritokanan();
    kanantokiri();
//    kiritoR();
//    Rtokanan();
//    kanantokiriN();
    kiritokananN();
//    kanantokiriN();
//    kiritokananN();
    kanantoR();

 
  counter = 20; 
  goto awal;   
 }
 if (counter == 20 && data == 21)/////////////////////
{
  for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_2[i];
     }
     MotionPagePlay(posready,12000, 0);  
   for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_1[i];
     }
     MotionPagePlay(posready,15000, 0);  
  counter = 21; 
  goto awal;   
 }
 if (counter == 21 && data == 22)/////////////////////
{
  ERISAKANAN();
  ERISAKIRI();
  for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_1[i];
     }
     MotionPagePlay(posready,9000, 2000);
  ERISAKANAN();
  ERISAKIRI();
   ERISAKANAN();
  ERISAKIRI();
//  ERISAKANAN();
//  ERISAKIRI();
   
//     for (int i=0;i<28;i++)
//     {
//       posready[i]= geol1[i];
//     }
//     MotionPagePlay(posready,15000, 0);
//     
//     for (int i=0;i<28;i++)
//     {
//       posready[i]= geol2[i];
//     }
//     MotionPagePlay(posready,15000, 0);
   for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_1[i];
     }
     MotionPagePlay(posready,10000, 0);  
  counter = 22; 
  goto awal;   
 }
  if (counter == 22 && data == 23)
{
      for (int i=0;i<28;i++)
    {
       posready[i]= jongkok_2[i];
     }
     MotionPagePlay(posready,12000, 0);
     
     for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_1[i];
     }
     MotionPagePlay(posready,15000, 2000);
  counter = 23; 
  goto awal;   
 }

 if (counter == 23 && data == 24)/////////////////////
{
//  Serial3.write(2);
      Rtokanan();
    kanantokiri();
    kiritokananN();
    kanantokiriN();
    kiritokananN();
    kanantokiri();
    kiritokanan();
//    kanantokiri();
//    kiritokanan();
//    kanantokiri();
//    kiritokanan();
//    kanantokiri();
//    kiritokanan();
    kanantoR();
  counter = 24; 
  goto awal;   
 }
 if (counter == 24 && data == 25)
{
    for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_2[i];
     }
     MotionPagePlay(posready,12000, 0);
  counter = 25; 
  goto awal;   
}
 if (counter == 25 && data == 26)
{
    for (int i=0;i<28;i++)
     {
       posready[i]= jongkokkiri_2[i];
     }
     MotionPagePlay(posready,10000, 0); 
  counter = 26; 
  goto awal;   
}




 


}













void MotionPagePlay(word * wGoalPos, word wTimeMill, word wPauseTime)//wgoalpos= derajat servo, wtimemill= waktu eksekusi , wpausetime =delay
{
  delay(wPauseTime);
  word wNumOfStep = wTimeMill / 28;
  word wCount;
  int i = 0;
  int j = 1;
  word wTempGoalPos[28];
  for (wCount = 0; wCount < wNumOfStep; wCount++)
  {
    for (i = 0; i<28; i++)
    {
      if(wGoalPos[i] > PrevGoalPos[i])
        GoalPos[i] = PrevGoalPos[i] + (wGoalPos[i] - PrevGoalPos[i]) * wCount / wNumOfStep;
      else
        GoalPos[i] = PrevGoalPos[i] - (PrevGoalPos[i] - wGoalPos[i]) * wCount / wNumOfStep;
    }
    i=0;
    for(j = 1;j<=45;j+=3){
      SyncPage1[j] = GoalPos[i];
      i++;
    }
    for(j = 1;j<=39;j+=3){
      SyncPage2[j] = GoalPos[i];
      i++; 
    }
    Dxl.setPacketType(DXL_PACKET_TYPE1);
    Dxl1.setPacketType(DXL_PACKET_TYPE2);
    Dxl.syncWrite(30,2, SyncPage1, 45); //
    Dxl1.syncWrite(30,2, SyncPage2, 39); //

  }
  for (i = 0; i<28; i++)
  {
    PrevGoalPos[i] = wGoalPos[i];
  }
}




  //////////////////////////////////////////////////////////// ready to kanan
void Rtokanan()
{
     for (int i=0;i<28;i++)
     {
       posready[i]= Rtokanan_0[i];
     }
     MotionPagePlay(posready, 8000, 100);
     for (int i=0;i<28;i++)
     {
       posready[i]= Rtokanan_1[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= Rtokanan_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= Rtokanan_3[i];
     }
     MotionPagePlay(posready, 8000, 0);
   }  
  
  
     //////////////////////////////////////////////////////////// kanan to kiri
void kanantokiri()
{
     for (int i=0;i<28;i++)
     {
       posready[i]= kanantokiri_0[i];
     }
     MotionPagePlay(posready, 8000, 100);
     for (int i=0;i<28;i++)
     {
       posready[i]= kanantokiri_1[i];
     }
     MotionPagePlay(posready, 5000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= kanantokiri_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= kanantokiri_3[i];
     }
     MotionPagePlay(posready, 8000, 0);     
   }    
   
   
     //////////////////////////////////////////////////////////// kiri to kanan
void kiritokanan()
{
     for (int i=0;i<28;i++)
     {
       posready[i]= kiritokanan_0[i];
     }
     MotionPagePlay(posready,8000, 100);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokanan_1[i];
     }
     MotionPagePlay(posready, 5000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokanan_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokanan_3[i];
     }
     MotionPagePlay(posready, 8000, 0);
   }
   
     //////////////////////////////////////////////////////////// kanan to R
void kanantoR()
{
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantoR_0[i];
     }
     MotionPagePlay(posready, 8000, 100);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantoR_1[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantoR_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantoR_3[i];
     }
     MotionPagePlay(posready, 8000, 0);  
   }  
   
     //////////////////////////////////////////////////////////// kiriTOR
    
void kiritoR()
{
     for (int i=0;i<28;i++)
     {
       posready[i]= kiritoR_0[i];
     }
     MotionPagePlay(posready,8000, 100);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritoR_1[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritoR_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritOR_3[i];
     }
     MotionPagePlay(posready, 8000, 0);
   }
////////////////////////////////////////////////////////////ERISA KANAN
void ERISAKANAN()
{
     for (int i=0;i<28;i++)
     {
       posready[i]= ERISAKANAN1[i];
     }
     MotionPagePlay(posready, 5000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= ERISAKANAN2[i];
     }
     MotionPagePlay(posready, 5000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= ERISAKANAN3[i];
     }
     MotionPagePlay(posready, 8000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= ERISAKANAN4[i];
     }
     MotionPagePlay(posready, 5000, 50);
   } 
   /////////////////////////////////////////////////ERISA KIRI
   
   void ERISAKIRI()
{
     for (int i=0;i<28;i++)
     {
       posready[i]= ERISAKIR1[i];
     }
     MotionPagePlay(posready, 5000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= ERISAKIR2[i];
     }
     MotionPagePlay(posready, 5000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= ERISAKIR3[i];
     }
     MotionPagePlay(posready, 8000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= ERISAKIR4[i];
     }
     MotionPagePlay(posready, 5000, 50);
   } 
  
  
    //////////////////////////////////////////////////////////// ready to kanan TURUN
void RtokananT()
{
     for (int i=0;i<28;i++)
     {
       posready[i]= RtokananT_0[i];
     }
     MotionPagePlay(posready, 8000, 100);
     for (int i=0;i<28;i++)
     {
       posready[i]= RtokananT_1[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= RtokananT_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= RtokananT_3[i];
     }
     MotionPagePlay(posready, 8000, 0);
   }  
//  
   ////////////////////////////////////////////////////////////kanan to kiri TURUN

void kanantokiriT()
{
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantokiriT_0[i];
     }
     MotionPagePlay(posready, 8000, 100);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantokiriT_1[i];
     }
     MotionPagePlay(posready, 5000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantokiriT_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantokiriT_3[i];
     }
     MotionPagePlay(posready, 8000, 0);     
   }    
   
   
     //////////////////////////////////////////////////////////// kiri to kanan TURUN
void kiritokananT()
{
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananT_0[i];
     }
     MotionPagePlay(posready,8000, 100);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananT_1[i];
     }
     MotionPagePlay(posready, 5000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananT_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananT_3[i];
     }
     MotionPagePlay(posready, 8000, 0);
   }
  
     //////////////////////////////////////////////////////////// kanan to R
void kanantoRT()
{
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantoRT_0[i];
     }
     MotionPagePlay(posready, 8000, 100);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantoRT_1[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantoRT_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantoRT_3[i];
     }
     MotionPagePlay(posready, 8000, 0);  
   } 

  //////////////////////////////////////////////////////////// ready to kanan NAIK
void RtokananN()
{
     for (int i=0;i<28;i++)
     {
       posready[i]= RtokananN_0[i];
     }
     MotionPagePlay(posready, 8000, 100);
     for (int i=0;i<28;i++)
     {
       posready[i]= RtokananN_1[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= RtokananN_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= RtokananN_3[i];
     }
     MotionPagePlay(posready, 8000, 0);
   }  
//  
   ////////////////////////////////////////////////////////////kanan to kiri NAIK

void kanantokiriN()
{
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantokiriN_0[i];
     }
     MotionPagePlay(posready, 8000, 100);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantokiriN_1[i];
     }
     MotionPagePlay(posready, 5000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantokiriN_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantokiriN_3[i];
     }
     MotionPagePlay(posready, 8000, 0);     
   }    
   
   
     //////////////////////////////////////////////////////////// kiri to kanan NAIK
void kiritokananN()
{
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananN_0[i];
     }
     MotionPagePlay(posready,8000, 100);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananN_1[i];
     }
     MotionPagePlay(posready, 5000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananN_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananN_3[i];
     }
     MotionPagePlay(posready, 8000, 0);
   }
  
  //  
   ////////////////////////////////////////////////////////////kanan to kiri NAIK

void kanantokiriN1()
{
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantokiriN1_0[i];
     }
     MotionPagePlay(posready, 8000, 100);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantokiriN1_1[i];
     }
     MotionPagePlay(posready, 5000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantokiriN1_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kanantokiriN1_3[i];
     }
     MotionPagePlay(posready, 8000, 0);     
   }    
   
   
     //////////////////////////////////////////////////////////// kiri to kanan NAIK
void kiritokananN1()
{
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananN1_0[i];
     }
     MotionPagePlay(posready,8000, 100);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananN1_1[i];
     }
     MotionPagePlay(posready, 5000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananN1_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananN1_3[i];
     }
     MotionPagePlay(posready, 8000, 0);
   }
   ////////////////////////////////////////////////////////////JALAN ZONA A
 void jongkok2()
 { for (int i=0;i<28;i++)
     {
       posready[i]= jongkokkanan_1[i];
     }
     MotionPagePlay(posready,10000, 0); 
   for (int i=0;i<28;i++)
     {
       posready[i]= jongkokkiri_2[i];
     }
     MotionPagePlay(posready,10000, 5000); 
     for (int i=0;i<28;i++)
     {
       posready[i]= jongkokkanan_1[i];
     }
     MotionPagePlay(posready,10000, 5000); 
   for (int i=0;i<28;i++)
     {
       posready[i]= jongkokkiri_2[i];
     }
     MotionPagePlay(posready,10000, 5000); 
     
     for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_1[i];
     }
     MotionPagePlay(posready,9000, 0);
     
 } 
 
 
    ////////////////////////////////////
    void ROTASIKIRI()
 {
     for (int i=0;i<12;i++)
     {
       posready[i]= ROTASIKIRI1[i];
     }
     MotionPagePlay(posready,10000, 0);
     
     for (int i=0;i<12;i++)
     {
       posready[i]= ROTASIKIRI2[i];
     }
     MotionPagePlay(posready,6000, 0);
       for (int i=0;i<12;i++)
     {
       posready[i]= ROTASIKIRI3[i];
     }
     MotionPagePlay(posready,6000, 0);
     
     for (int i=0;i<12;i++)
     {
       posready[i]= ROTASIKIRI4[i];
     }
     MotionPagePlay(posready,6000, 0);
       for (int i=0;i<12;i++)
     {
       posready[i]= ROTASIKIRI5[i];
     }
     MotionPagePlay(posready,6000, 0);
     
     for (int i=0;i<12;i++)
     {
       posready[i]= ROTASIKIRI6[i];
     }
     MotionPagePlay(posready,8000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= ROTASIKIRI7[i];
     }
     MotionPagePlay(posready,10000, 0);
 }
       ////////////////////////////////////
   void ROTASIKANAN()
 {
     for (int i=0;i<12;i++)
     {
       posready[i]= ROTASIKANAN1[i];
     }
     MotionPagePlay(posready,10000, 0);
     
     for (int i=0;i<12;i++)
     {
       posready[i]= ROTASIKANAN2[i];
     }
     MotionPagePlay(posready,6000, 0);
       for (int i=0;i<12;i++)
     {
       posready[i]= ROTASIKANAN3[i];
     }
     MotionPagePlay(posready,6000, 0);
     
     for (int i=0;i<12;i++)
     {
       posready[i]= ROTASIKANAN4[i];
     }
     MotionPagePlay(posready,6000, 0);
       for (int i=0;i<12;i++)
     {
       posready[i]= ROTASIKANAN5[i];
     }
     MotionPagePlay(posready,6000, 0);
     
     for (int i=0;i<12;i++)
     {
       posready[i]= ROTASIKANAN6[i];
     }
     MotionPagePlay(posready,8000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= ROTASIKANAN7[i];
     }
     MotionPagePlay(posready,10000, 0);
 }
  ///////////////////////////////////////////
   void jongkok1()
 { for (int i=0;i<28;i++)
     {
       posready[i]= jongkokkanan_1[i];
     }
     MotionPagePlay(posready,10000, 0); 
   for (int i=0;i<28;i++)
     {
       posready[i]= jongkokkiri_2[i];
     }
     MotionPagePlay(posready,10000, 5000); 
     
     for (int i=0;i<28;i++)
     {
       posready[i]= jongkok_1[i];
     }
     MotionPagePlay(posready,9000, 5000);
     
 } 
 
 
      //////////////////////////////////////////////////////////// kanan to kiri
void kanantokiriB()
{
     for (int i=0;i<28;i++)
     {
       posready[i]= kanantokiriB_0[i];
     }
     MotionPagePlay(posready, 8000, 100);
     for (int i=0;i<28;i++)
     {
       posready[i]= kanantokiriB_1[i];
     }
     MotionPagePlay(posready, 5000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= kanantokiriB_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<28;i++)
     {
       posready[i]= kanantokiriB_3[i];
     }
     MotionPagePlay(posready, 8000, 0);     
   }    
   
   
     //////////////////////////////////////////////////////////// kiri to kanan
void kiritokananB()
{
     for (int i=0;i<28;i++)
     {
       posready[i]= kiritokananB_0[i];
     }
     MotionPagePlay(posready,8000, 100);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananB_1[i];
     }
     MotionPagePlay(posready, 5000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananB_2[i];
     }
     MotionPagePlay(posready, 3000, 0);
     for (int i=0;i<12;i++)
     {
       posready[i]= kiritokananB_3[i];
     }
     MotionPagePlay(posready, 8000, 0);
   }
   


