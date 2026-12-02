def pop(self, index=None):
    item_index_map = self.item_index_map
    len_self = len(item_index_map)
    if index is None or index == -1 or index == len_self - 1:
        ret = self.item_list.pop()
        del item_index_map[ret]
    else:
        # Handle popping from non-last position
        real_index = self._get_real_index(index)
        ret = self.item_list[real_index]
        self.item_list[real_index] = _MISSING
        del item_index_map[ret]
        self._add_dead(real_index)
        self._cull()
    return ret
