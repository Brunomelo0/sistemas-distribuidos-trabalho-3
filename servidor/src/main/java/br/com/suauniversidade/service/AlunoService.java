package br.com.suauniversidade.service;

import br.com.suauniversidade.exception.NaoRemuneravelException;
import br.com.suauniversidade.model.Aluno;
import br.com.suauniversidade.model.Remuneravel;
import org.springframework.stereotype.Service;

@Service
public class AlunoService {

    public double emitirFolhaPagamento(Aluno aluno) {
        if (!(aluno instanceof Remuneravel)) {
            throw new NaoRemuneravelException(
                    "Aluno do tipo " + aluno.getTipo() + " nao e' Remuneravel.");
        }
        Remuneravel remuneravel = (Remuneravel) aluno;
        double pagamento = remuneravel.calcularPagamento();
        System.out.printf("  [aluno-service] Folha de %s: R$ %.2f (%d dias, bolsa R$ %.2f)%n",
                aluno.getNome(), pagamento,
                remuneravel.getDiasTrabalhados(), remuneravel.getValorBolsa());
        return pagamento;
    }
}
