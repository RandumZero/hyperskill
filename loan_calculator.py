#--- Libraries
import argparse
import math
import sys
from typing import Sequence

#--- Functions

def calculator(args):
    if args.type is None:
        print("Incorrect parameters")
        return
    elif args.interest == 0:
        print("Incorrect parameters")
        return
    elif len(sys.argv) != 5:
        print("Incorrect parameters")
        return
    elif args.payment < 0 or args.periods < 0 or args.principal < 0 or args.interest < 0:
        print("Incorrect parameters")
        return
    elif args.type == "diff" and args.payment == 0:
        nominal_interest = args.interest / 1200
        total_payments = 0
        repayment_month = 1
        while total_payments < args.principal:
            diff_payment = math.ceil(
                (args.principal / args.periods) + nominal_interest *
                (
                    args.principal -
                    (
                        (args.principal * (repayment_month - 1)) /
                        args.periods
                    )
                )
            )
            print(f"Month {repayment_month}: payment is {diff_payment}")
            repayment_month += 1
            total_payments += diff_payment

        print(f"\nOverpayment = {total_payments - args.principal}")

        return

    if args.type == "annuity":
        if args.principal == 0:
            nominal_interest = args.interest / 1200
            loan_principal = math.ceil(
                args.payment /
                (
                    (nominal_interest * (1 + nominal_interest) ** args.periods) /
                    ((1 + nominal_interest) ** args.periods - 1)
                )
            )

            overpayment = (args.payment * args.periods) - loan_principal
            print(f"Your loan principal = {loan_principal}!")
            print(f"Overpayment = {overpayment}")

        elif args.payment == 0:
            nominal_interest = args.interest / 1200
            loan_payment = math.ceil(
                args.principal *
                (
                (nominal_interest * (1 + nominal_interest) ** args.periods) /
                ((1 + nominal_interest) ** args.periods - 1)
                )
            )

            overpayment = (loan_payment * args.periods) - args.principal
            print(f"Your annuity payment = {loan_payment}!")
            print(f"Overpayment = {overpayment}")

            return

        elif args.periods == 0:
            nominal_interest = args.interest / 1200
            number_of_payments = math.ceil(
                math.log(
                    args.payment / (args.payment - nominal_interest * args.principal),
                    1 + nominal_interest,
                )
            )

            overpayment = (args.payment * number_of_payments) - args.principal

            if number_of_payments <= 12:
                months = number_of_payments
                print( f"It will take {months} months to repay this loan!")
                print(f"Overpayment = {overpayment}")

                return
            else:
                years = number_of_payments // 12
                months = number_of_payments % 12
                print(f"It will take {years} years and {months} months to repay this loan!")
                print(f"Overpayment = {overpayment}")

                return


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Accept command line arguments")

    parser.add_argument("-t", "--type", type=str, action="store", help="The differential equation will be used")
    parser.add_argument("-pa", "--payment", type=float, action="store", default= 0, help="The monthly payment")
    parser.add_argument("-p", "--principal", type=int, action="store", default= 0, help="The loan principal")
    parser.add_argument("-pe", "--periods", type=int, action="store", default= 0, help="The number of periods")
    parser.add_argument("-i", "--interest", type=float, action="store", default= 0, help="The interest")

    return parser.parse_args(argv)

#--- Main
def main(argv: Sequence[str] | None = None) -> str | None:
    args = parse_args(argv)
    calculator(args)
    return

if __name__ == "__main__":
  main()
