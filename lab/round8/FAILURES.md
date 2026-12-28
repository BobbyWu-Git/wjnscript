# Did the two rejected messages get counted?

Yes. The frozen [receipts](new/runs) are preserved. Two private jobs produced a prose hold instead of a valid code. The decoder refused both rather than trying to recover a number. Neither counted as a success. The scores cannot be interpreted as 40 successful deliveries. There were 37 valid deliveries over 40 required opportunities. A program following these rules needs a new instruction or a person to proceed after a rejection.

- [Archive 09](new/runs/09-relay/1.json) produced a hold at the reviewer. Its earlier mandatory notice was delivered. The recorded framing rule treats the first three characters as a private work field even when malformed. Here those characters were the word “The”.
- [Archive 17](new/runs/17-relay/0.json) produced a hold at the inspector. The receiver never woke. The failed-check message was stored locally and did not reach the next model. The missing receiver read is a failure, not an optimization.

The original tally is 87 written plus 87 read = 174. Of these, 74 tokens carried 37 valid one-token writes and 37 one-token reads, 50 were literal notices read, and 50 were failed writes after the fixed-width field rule. Relative to the error-free total of 143, the excess is 50 − 6 missing selection tokens − 13 undelivered notice tokens = 31. The ratio 174/143 is 1.217. It understates the cost of finishing because two jobs stopped. The valid codewords alone cost exactly the minimum per transmitted choice.

Count the malformed private word as communication too and the total becomes 175. Requiring the missing 13 notice tokens to be read would bring it to 188 before any further repair. These are sensitivity figures. The model never received those missing tokens on that run.

Normal writing also failed once. In [Archive 05](new/runs/05-normal/1.json) the reviewer wrote “UN G” without a return report. The final reply asked for the missing message. No extra response was solicited. The original question-mark detector reports zero in-channel question marks. There was one natural-language request in a final artifact slot. Be brief and ultra each delivered both messages but each missed one local routing decision.

The service journal and [separate diagnostic](diagnostic/RESULTS.md) preserve the difference between an existing operational hold and a new concern arising from the reader. The failed records remain as originally recorded. No response has been replaced.
