package br.com.suauniversidade.service;

import br.com.suauniversidade.exception.RecursoNaoEncontradoException;
import br.com.suauniversidade.model.Curso;
import br.com.suauniversidade.model.Departamento;
import br.com.suauniversidade.repository.RepositorioObjetos;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class DepartamentoService {

    private final RepositorioObjetos repositorio;

    public DepartamentoService(RepositorioObjetos repositorio) {
        this.repositorio = repositorio;
    }

    public Departamento criarDepartamento(String nome) {
        Departamento departamento = repositorio.registrarDepartamento(new Departamento(nome));
        System.out.printf("  [departamento-service] Departamento criado: %s (%s)%n",
                nome, departamento.getId());
        return departamento;
    }

    public List<Curso> listarCursosDepartamento(String idDepartamento) {
        Departamento departamento = repositorio.resolverDepartamento(idDepartamento);
        if (departamento == null) {
            throw new RecursoNaoEncontradoException("Departamento nao encontrado: " + idDepartamento);
        }
        System.out.printf("  [departamento-service] Departamento %s tem %d cursos%n",
                departamento.getNome(), departamento.getCursos().size());
        return departamento.getCursos();
    }
}
