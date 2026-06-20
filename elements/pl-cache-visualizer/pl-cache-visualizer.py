import prairielearn as pl
import lxml.html
import chevron
import base64
import hashlib
import os
import json
from html import unescape
from analyser_vis import Analyser
from cachesim_vis import Cache, CacheConfig, CacheSimulator, extract_tag, extract_index, extract_block_offset


def prepare(element_html, data):
    element = lxml.html.fragment_fromstring(element_html)
    required_attribs = ['size', 'bsize', 'asso', 'addrs']
    optional_attribs = ['addrbits', 'safe-mode']
    pl.check_attribs(element, required_attribs, optional_attribs)

    if element.text is None:
        raise Exception('Code cannot be added inside html element.')


def render(element_html, data):
    element = lxml.html.fragment_fromstring(element_html)
    uuid = pl.get_uuid()
    size = pl.get_integer_attrib(element, 'size', 0)
    bsize = pl.get_integer_attrib(element, 'bsize', 0)
    asso = pl.get_integer_attrib(element, 'asso', 0)
    addrbits = pl.get_integer_attrib(element, 'addrbits', 32)
    addresses = json.loads(pl.get_string_attrib(element, 'addrs', ''))
    safe = pl.get_boolean_attrib(element, 'safe-mode', False)
    sets = size//bsize//asso

    if element.text is not None:
        c_code = unescape(str(element.text))
    else:
        c_code = ''

    try:
        analyser = Analyser(size, bsize, asso, addrbits)
        varList = analyser.runcode(c_code, addresses, safe)
        log = analyser.get_log()
        jsons = list()
        cache_config = CacheConfig(size, bsize, asso, addrbits)
        for record in log:
            index_bits = extract_index(record['address'], cache_config)
            block_offset = extract_block_offset(
                record['address'], cache_config)
            jsons.append({'offset_bits': block_offset, 'index_bits': index_bits, 'LRU' : record['LRU'], 
                          'block_num': record['block_num'], 'varname': record['name'], 'elem_size': record['size'], 'hit': record['hit'], 'elem_index': record['index']})

        varDims = dict()
        for var in varList:
            varDims[var.get_varname()] = var.get_dimensions()

        varSizes = dict()
        for var in varList:
            varSizes[var.get_varname()] = var.get_size()

        options = {
            'size': size,
            'bsize': bsize,
            'asso': asso,
            'sets': sets,
            'addrbits': addrbits,
            'varSizes': json.dumps(varSizes),
            'varDims': json.dumps(varDims)
        }

        html_params = {
            'uuid': uuid,
            'json': json.dumps(jsons),
            'options': json.dumps(options, allow_nan=False)
        }

        with open('pl-cache-visualizer.mustache', 'r', encoding='utf-8') as f:
            html = chevron.render(f, html_params).strip()

    except Exception as e:
        html =  str(e)

    return html
