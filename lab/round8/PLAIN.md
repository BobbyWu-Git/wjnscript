# The limit in plain words

Two reviewers have three choices each. For every choice exactly one of two records is current. A service already saw the files change and the tests finish. What it lacks is the reviewer’s selection.

There are eight possible answers to three yes-or-no questions. An agent can send any one of eight ordinary digits. For instance 5 means second, first, second. The receiving agent alone knows which work bin those choices lead to. The sender types one token and the receiver reads one. The service writes out the names in full for later inspection.

Could another language use less? With a self-delimiting message it cannot. If saying nothing were a complete word, the listener could never distinguish it from the start of a nonempty word. So when eight outcomes must be distinguished, a sender must send at least one token. The same argument applies on the receiving side. A middle program cannot conjure a private choice it never received. All eight digits actually fit, so the lower and upper bounds meet.

The conclusion depends on what counts as a signal. If the transport reliably announces the end of even an empty message at no cost, one choice can use silence. For eight equally likely choices the exact average on each side becomes seven eighths of a token. If silence might mean a crash or a delay, relying on it is a mistake. The practical decoder rejects missing codes.

If the service already knows the decision and can act locally, the cost can be zero. If a warning must reach a person or a receiving model, keep the whole sentence. Its cost belongs beside the choice. A digit never authorizes a release.

The guarantee concerns carrying the right choice, not picking it correctly. A model might misread a note or perform the wrong action with an impeccable message. That is why we test actual job outcomes separately. An unrestricted conversation could have eight possible decisions, eight million, or none. Without the task and the prior knowledge there is no single number that bounds them all.

[Formal assumptions and proof](../PROOF.md) · [Independent challenge](review/draft.json) · [Finite check](finite.json)
