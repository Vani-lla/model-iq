def to_plotly_json(self):
    props = {}
    # Add the wildcard properties data-* and aria-*
    props.update(
        {
            k: getattr(self, k)
            for k in self.__dict__
            if any(
                k.startswith(w)
                # pylint:disable=no-member
                for w in self._valid_wildcard_attributes
            )
        }
    )
    # Add all other properties that are not wildcard attributes
    props.update(
        {
            k: getattr(self, k)
            for k in self.__dict__
            if not any(
                k.startswith(w)
                # pylint:disable=no-member
                for w in self._valid_wildcard_attributes
            )
            and k != "_valid_wildcard_attributes"
        }
    )
    as_json = {
        "props": props,
        "type": self._type,  # pylint: disable=no-member
        "namespace": self._namespace,  # pylint: disable=no-member
    }

    return as_json
