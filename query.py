get_data_query = """
select
hlprenp.perodp as UniqueReference,
--uniref.VCVAIC AS Uniref,
sku.cotxtc as Item,
hlartip.arlart as ItemDescription,
hllprgp.lgqlpg as QuantityPicked,
hllprgp.lgqlpg as Quantity,
--constant "EA" as Uom
hlgeinp.gelot3 as CountryOfOrigin,
to_char(cast(usp.cotxtc as decimal(10,2)) / 100, 'FM9999999990.00') as PieceValue,
to_char((cast(usp.cotxtc as decimal(10,2)) / 100)*hllprgp.lgqlpg, 'FM9999999990.00') as LineValue, --looks like it's the same as PieceValue BUT DOUBLE CHECK! mapping says "Quantity of the line * piece value (with decimals)" aaah! it has to be multiplied by the number of pieces I think
cur.cotxtc as Currency,
to_char(cast(fcv.cotxtc as decimal(10,2)) /100, 'FM9999999990.00') as PieceValueNonBonded,
to_char(cast(bov.cotxtc as decimal(10,2)) /100, 'FM9999999990.00') as PieceValueBonded,
hlgeinp.gepnge as NettWeight,
hlgeinp.gepbge as GrossWeight
--constant "KG" as UnitOfWeight
from
DE_NL_PRD.hllprgp
    INNER JOIN DE_NL_PRD.hlprplp ON hllprgp.lgnann = hlprplp.p1nann 
                             AND hlprplp.p1nlpr = hllprgp.lgnlpr
    LEFT JOIN DE_NL_PRD.hlprenp ON hlprplp.p1nanp = hlprenp.penann
                             AND hlprplp.p1npre = hlprenp.penpre
    LEFT JOIN DE_NL_PRD.HLODPLP ON HLPRPLP.P1NODP = HLODPLP.OLNODP
                             AND HLPRPLP.P1NLOP = HLODPLP.OLNLOP
    INNER JOIN DE_NL_PRD.hlgeinp ON lgngei = gengei
    LEFT JOIN DE_NL_PRD.hlartip ON gecart=arcart
    LEFT JOIN DE_NL_PRD.hlcommp sku ON sku.CONCOM = OLNCOM
                            AND sku.cocfic = 'HLODPLP'
                            AND sku.cocfco = 'SKU'
    LEFT JOIN DE_NL_PRD.hlcommp usp ON usp.CONCOM = OLNCOM
                            AND usp.cocfic = 'HLODPLP'
                            AND usp.cocfco = 'USP'
    LEFT JOIN DE_NL_PRD.hlcommp cur ON cur.CONCOM = OLNCOM
                            AND cur.cocfic = 'HLODPLP'
                            AND cur.cocfco = 'CUR'
    LEFT JOIN DE_NL_PRD.hlcommp fcv ON fcv.CONCOM = OLNCOM
                            AND fcv.cocfic = 'HLODPLP'
                            AND fcv.cocfco = 'FCV'
    LEFT JOIN DE_NL_PRD.hlcommp bov ON bov.CONCOM = OLNCOM
                            AND bov.cocfic = 'HLODPLP'
                            AND bov.cocfco = 'BOV'
    LEFT JOIN DE_NL_PRD.hlvaicp uniref ON hlprenp.PENOBJ = uniref.VCNOBJ
                            AND uniref.VCCICM = 'TP05_UREF'
WHERE
hlprenp.perodp = 'queryprompt1'
"""
